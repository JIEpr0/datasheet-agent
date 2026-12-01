"""Semantic domain classification and dual-path candidate recall (Reading + Retrieval)."""

from __future__ import annotations

import asyncio
import logging
import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Protocol

from llama_index.core.schema import NodeWithScore

from datasheet_agent.domain import ElementType
from datasheet_agent.extraction.models import ParameterSpec, SectionDomain
from datasheet_agent.reading.catalog import SectionRecord
from datasheet_agent.reading.service import ReadingService, section_title_for
from datasheet_agent.retrieval.hybrid import RetrievalMode
from datasheet_agent.retrieval.service import SearchBatchQuery

logger = logging.getLogger(__name__)

_DOMAIN_RULES: list[tuple[SectionDomain, re.Pattern[str]]] = [
    (
        SectionDomain.ABSOLUTE_MAX_RATINGS,
        re.compile(
            r"absolute\s+max|maximum\s+ratings?|limiting\s+values?|stress\s+ratings?|"
            r"绝对最大额定|极限参数|最大额定值",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.RECOMMENDED_OPERATING,
        re.compile(
            r"recommended\s+operating|operating\s+conditions?|operating\s+range|"
            r"推荐工作条件|建议工作条件|工作条件",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.SWITCHING_TIMING,
        re.compile(
            r"switching\s+characteristics?|timing\s+requirements?|timing\s+characteristics?|"
            r"ac\s+electrical|dynamic\s+characteristics?|时序特性|开关特性|动态特性",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.ELECTRICAL_CHARACTERISTICS,
        re.compile(
            r"electrical\s+characteristics?|dc\s+characteristics?|static\s+characteristics?|"
            r"specifications?|electrical\s+parameters?|电气特性|电性能|规格参数|技术指标",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.THERMAL_CHARACTERISTICS,
        re.compile(
            r"thermal\s+information|thermal\s+characteristics?|thermal\s+resistance|"
            r"热特性|热阻",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.PIN_FUNCTIONS,
        re.compile(
            r"pin\s+config|pin\s+functions?|pin\s+description|pin\s+assignment|pinout|"
            r"terminal\s+functions?|引脚定义|管脚定义|引脚功能|引脚说明",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.PACKAGE_ORDERING,
        re.compile(
            r"ordering\s+information|package\s+information|mechanical\s+data|dimensions|"
            r"封装信息|订购信息|订货信息|外形尺寸|材质",
            re.IGNORECASE,
        ),
    ),
    (
        SectionDomain.APPLICATION_NOTES,
        re.compile(
            r"application|design\s+requirements?|capacitor\s+selection|layout\s+guidelines?|"
            r"functional\s+description|detailed\s+description|features|"
            r"(?:input\s+and\s+output\s+)?capacitor\s+requirements?|"
            r"应用说明|应用信息|电容选择|电容要求",
            re.IGNORECASE,
        ),
    ),
]

_ELEC_HEADER_HINTS = {"min", "typ", "max", "unit", "units", "test conditions", "conditions"}


class RetrievalGateway(Protocol):
    async def search_batch(
        self,
        document_id: str,
        queries: list[SearchBatchQuery],
        *,
        mode: RetrievalMode = RetrievalMode.HYBRID,
        rerank: bool = True,
    ) -> list[list[NodeWithScore]]: ...


@dataclass(frozen=True)
class CandidateBlock:
    """One evidence-addressable chunk prepared for structured extraction."""

    chunk_id: str
    page: int | None
    section_id: str | None
    section_title: str | None
    section_domain: SectionDomain
    element_type: str
    text: str
    table_title: str | None = None
    column_headers: tuple[str, ...] = ()
    footnotes: tuple[str, ...] = ()
    source_path: str = "table_traversal"
    sequence: int = 0


@dataclass(frozen=True)
class CandidateBatch:
    """Token-bounded batch of candidate blocks belonging to one semantic domain."""

    section_domain: SectionDomain
    blocks: tuple[CandidateBlock, ...]
    target_parameter_keys: tuple[str, ...] = field(default_factory=tuple)


def classify_section_domain(
    heading_path: Sequence[str],
    table_title: str | None = None,
    column_headers: Sequence[str] = (),
) -> SectionDomain:
    """Classify a section or table into a canonical datasheet semantic domain."""
    # Check most specific title first (table_title, then leaf heading, then full heading path).
    candidates = [
        table_title or "",
        heading_path[-1] if heading_path else "",
        " > ".join(heading_path),
    ]
    for text in candidates:
        if not text.strip():
            continue
        for domain, pattern in _DOMAIN_RULES:
            if pattern.search(text):
                return domain

    # Secondary heuristic: column headers with Min/Typ/Max/Unit strongly indicate specs table.
    lower_headers = {header.strip().lower() for header in column_headers if header.strip()}
    if len(lower_headers & _ELEC_HEADER_HINTS) >= 2:
        return SectionDomain.ELECTRICAL_CHARACTERISTICS
    return SectionDomain.OTHER


class CandidateLocator:
    """Dual-path candidate collector: structured table/section traversal + hybrid retrieval."""

    def __init__(
        self,
        reading: ReadingService,
        retrieval: RetrievalGateway | None = None,
        *,
        batch_max_chars: int = 12_000,
        retrieval_limit_per_query: int = 8,
        max_sections_per_traversal: int = 40,
    ) -> None:
        self.reading = reading
        self.retrieval = retrieval
        self.batch_max_chars = batch_max_chars
        self.retrieval_limit_per_query = retrieval_limit_per_query
        self.max_sections_per_traversal = max_sections_per_traversal

    async def locate(
        self,
        document_id: str,
        specs: Sequence[ParameterSpec],
    ) -> list[CandidateBatch]:
        """Collect, enrich, deduplicate, and batch candidate blocks for target specs."""
        sections = await asyncio.to_thread(self._load_all_sections, document_id)
        blocks_by_id: dict[str, CandidateBlock] = {}

        # Path A: Structured section & table traversal via ReadingService.
        traversed = await asyncio.to_thread(self._traverse_sections, document_id, sections, specs)
        for block in traversed:
            blocks_by_id[block.chunk_id] = block

        # Path B: Hybrid retrieval supplement via RetrievalService (optional).
        if self.retrieval is not None:
            retrieved = await self._retrieve_supplement(document_id, specs)
            for block in retrieved:
                if block.chunk_id not in blocks_by_id:
                    blocks_by_id[block.chunk_id] = block

        # Fallback: if neither path matched anything (e.g. non-standard headings + no ES),
        # read leading table/text sections so extraction still sees the document.
        if not blocks_by_id and sections:
            fallback = await asyncio.to_thread(
                self._read_fallback_sections, document_id, sections[:12]
            )
            for block in fallback:
                blocks_by_id[block.chunk_id] = block

        ordered = sorted(blocks_by_id.values(), key=lambda item: (item.page or 0, item.sequence))
        return self._build_batches(ordered, specs)

    def _load_all_sections(self, document_id: str) -> list[SectionRecord]:
        sections: list[SectionRecord] = []
        cursor: str | None = None
        while True:
            page = self.reading.get_outline(document_id, cursor=cursor, limit=200)
            sections.extend(page.sections)
            if not page.truncated or page.next_cursor is None:
                break
            cursor = page.next_cursor
        return sections

    def _traverse_sections(
        self,
        document_id: str,
        sections: Sequence[SectionRecord],
        specs: Sequence[ParameterSpec],
    ) -> list[CandidateBlock]:
        wanted_domains: set[SectionDomain] = set()
        any_unrestricted = False
        for spec in specs:
            if spec.allowed_domains:
                wanted_domains.update(spec.allowed_domains)
            else:
                any_unrestricted = True

        selected: list[tuple[SectionRecord, SectionDomain]] = []
        for section in sections:
            domain = classify_section_domain(section.heading_path or (section.title,))
            has_tables = section.element_counts.get("table", 0) > 0
            if (
                any_unrestricted
                and has_tables
                or domain in wanted_domains
                or (
                    domain is SectionDomain.OTHER
                    and has_tables
                    and SectionDomain.OTHER in wanted_domains
                )
            ):
                selected.append((section, domain))

        selected = selected[: self.max_sections_per_traversal]
        blocks: list[CandidateBlock] = []
        for section, sec_domain in selected:
            # Prefer tables for tabular spec sections; include text for notes/pins/ordering.
            if sec_domain in {
                SectionDomain.APPLICATION_NOTES,
                SectionDomain.PIN_FUNCTIONS,
                SectionDomain.PACKAGE_ORDERING,
                SectionDomain.OTHER,
            }:
                element_types: list[str] | None = ["table", "text"]
            else:
                element_types = (
                    ["table", "text"] if section.element_counts.get("text", 0) <= 20 else ["table"]
                )
            blocks.extend(
                self._read_section_blocks(document_id, section, sec_domain, element_types)
            )
        return blocks

    def _read_fallback_sections(
        self, document_id: str, sections: Sequence[SectionRecord]
    ) -> list[CandidateBlock]:
        blocks: list[CandidateBlock] = []
        for section in sections:
            domain = classify_section_domain(section.heading_path or (section.title,))
            blocks.extend(
                self._read_section_blocks(document_id, section, domain, ["table", "text"])
            )
        return blocks

    def _read_section_blocks(
        self,
        document_id: str,
        section: SectionRecord,
        section_domain: SectionDomain,
        element_types: list[str] | None,
    ) -> list[CandidateBlock]:
        blocks: list[CandidateBlock] = []
        cursor: str | None = None
        while True:
            page = self.reading.read_sections(
                document_id,
                section_ids=[section.section_id],
                element_types=element_types,
                cursor=cursor,
                limit=100,
            )
            for item in page.blocks:
                chunk = item.chunk
                refined_domain = classify_section_domain(
                    chunk.heading_path or section.heading_path,
                    table_title=chunk.table_title,
                    column_headers=chunk.column_headers,
                )
                effective_domain = (
                    refined_domain if refined_domain is not SectionDomain.OTHER else section_domain
                )
                blocks.append(
                    CandidateBlock(
                        chunk_id=chunk.chunk_id,
                        page=chunk.page,
                        section_id=section.section_id,
                        section_title=section_title_for(section),
                        section_domain=effective_domain,
                        element_type=chunk.element_type.value,
                        text=chunk.row_text or chunk.text,
                        table_title=chunk.table_title,
                        column_headers=tuple(chunk.column_headers),
                        footnotes=tuple(chunk.footnotes),
                        source_path="table_traversal",
                        sequence=item.entry.seq,
                    )
                )
            if not page.truncated or page.next_cursor is None:
                break
            cursor = page.next_cursor
        return blocks

    async def _retrieve_supplement(
        self,
        document_id: str,
        specs: Sequence[ParameterSpec],
    ) -> list[CandidateBlock]:
        assert self.retrieval is not None
        queries: list[SearchBatchQuery] = []
        for spec in specs:
            terms = [spec.display_name, *spec.symbols[:3], *spec.aliases[:3]]
            query_text = " ".join(dict.fromkeys(term.strip() for term in terms if term.strip()))
            queries.append(
                SearchBatchQuery(
                    query_id=spec.key,
                    question=query_text or spec.key,
                    limit=self.retrieval_limit_per_query,
                )
            )

        collected_chunk_ids: list[str] = []
        # RetrievalService.search_batch accepts batches cleanly; keep <= 8 per batch.
        for offset in range(0, len(queries), 8):
            chunk_queries = queries[offset : offset + 8]
            try:
                results = await self.retrieval.search_batch(
                    document_id,
                    chunk_queries,
                    mode=RetrievalMode.HYBRID,
                    rerank=True,
                )
            except Exception:
                logger.warning(
                    "hybrid retrieval supplement failed; continuing with table traversal only",
                    extra={"document_id": document_id},
                    exc_info=True,
                )
                break
            for nodes in results:
                for node in nodes:
                    collected_chunk_ids.append(node.node.node_id)

        unique_ids = list(dict.fromkeys(collected_chunk_ids))
        if not unique_ids:
            return []
        return await asyncio.to_thread(self._enrich_retrieved_chunks, document_id, unique_ids)

    def _enrich_retrieved_chunks(
        self, document_id: str, chunk_ids: Sequence[str]
    ) -> list[CandidateBlock]:
        blocks: list[CandidateBlock] = []
        for chunk_id in chunk_ids:
            try:
                detail = self.reading.get_evidence(chunk_id, expected_document_id=document_id)
            except Exception:
                continue
            chunk = detail.chunk
            headers = (
                tuple(detail.table.column_headers)
                if detail.table is not None
                else tuple(chunk.column_headers)
            )
            table_title = (
                detail.table.table_title if detail.table is not None else chunk.table_title
            )
            footnotes = (
                tuple(detail.table.footnotes)
                if detail.table is not None
                else tuple(chunk.footnotes)
            )
            domain = classify_section_domain(
                chunk.heading_path or (detail.section.heading_path if detail.section else ()),
                table_title=table_title,
                column_headers=headers,
            )
            blocks.append(
                CandidateBlock(
                    chunk_id=chunk.chunk_id,
                    page=chunk.page,
                    section_id=detail.section.section_id if detail.section else None,
                    section_title=section_title_for(detail.section),
                    section_domain=domain,
                    element_type=chunk.element_type.value,
                    text=chunk.row_text or chunk.text
                    if chunk.element_type is ElementType.TABLE_ROW
                    else chunk.text,
                    table_title=table_title,
                    column_headers=headers,
                    footnotes=footnotes,
                    source_path="hybrid_retrieval",
                    sequence=detail.entry.seq,
                )
            )
        return blocks

    def _build_batches(
        self,
        blocks: Sequence[CandidateBlock],
        specs: Sequence[ParameterSpec],
    ) -> list[CandidateBatch]:
        by_domain: dict[SectionDomain, list[CandidateBlock]] = {}
        for block in blocks:
            by_domain.setdefault(block.section_domain, []).append(block)

        batches: list[CandidateBatch] = []
        for domain, domain_blocks in by_domain.items():
            # Select only parameters permitted in this semantic domain.
            eligible_keys = tuple(
                spec.key
                for spec in specs
                if domain not in spec.excluded_domains
                and (
                    not spec.allowed_domains
                    or domain in spec.allowed_domains
                    or domain is SectionDomain.OTHER
                )
            )
            if not eligible_keys:
                continue

            current: list[CandidateBlock] = []
            current_chars = 0
            for block in domain_blocks:
                block_chars = len(block.text) + sum(len(h) for h in block.column_headers) + 120
                if current and current_chars + block_chars > self.batch_max_chars:
                    batches.append(
                        CandidateBatch(
                            section_domain=domain,
                            blocks=tuple(current),
                            target_parameter_keys=eligible_keys,
                        )
                    )
                    current = []
                    current_chars = 0
                current.append(block)
                current_chars += block_chars
            if current:
                batches.append(
                    CandidateBatch(
                        section_domain=domain,
                        blocks=tuple(current),
                        target_parameter_keys=eligible_keys,
                    )
                )
        return batches
