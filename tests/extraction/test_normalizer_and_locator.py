"""Unit tests for domain classification, normalization, guardrails, and JSON parsing."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import httpx
import pytest

from datasheet_agent.domain import BoundingBox, Chunk, Document, DocumentStatus, ElementType
from datasheet_agent.extraction.extractor import extract_json_object
from datasheet_agent.extraction.locator import classify_section_domain
from datasheet_agent.extraction.models import (
    ExtractionStatus,
    RawParameterValues,
    SectionDomain,
    ValueType,
)
from datasheet_agent.extraction.normalizer import (
    RawCandidateFact,
    is_symbol_confused,
    parse_and_normalize_values,
    validate_and_merge_candidates,
)
from datasheet_agent.extraction.profiles import ProfileRegistry
from datasheet_agent.reading.catalog import CatalogEntry, DocumentCatalog, SectionRecord


def _build_catalog(tmp_path: Path, chunks: list[Chunk]) -> tuple[Document, DocumentCatalog]:
    chunks_path = tmp_path / "chunks.jsonl"
    entries: list[CatalogEntry] = []
    offset = 0
    with chunks_path.open("wb") as stream:
        for seq, chunk in enumerate(chunks):
            line = (json.dumps(chunk.model_dump(mode="json"), ensure_ascii=False) + "\n").encode()
            stream.write(line)
            sec_id = f"sec-{chunk.heading_path[0]}" if chunk.heading_path else "sec-preamble"
            entries.append(
                CatalogEntry(
                    chunk_id=chunk.chunk_id,
                    seq=seq,
                    byte_offset=offset,
                    byte_length=len(line),
                    parent_id=chunk.parent_id,
                    element_type=chunk.element_type,
                    section_id=sec_id,
                    page=chunk.page,
                )
            )
            offset += len(line)

    sections: dict[str, SectionRecord] = {}
    for entry, chunk in zip(entries, chunks, strict=True):
        if entry.section_id not in sections:
            title = chunk.heading_path[-1] if chunk.heading_path else "(preamble)"
            sections[entry.section_id] = SectionRecord(
                section_id=entry.section_id,
                ordinal=len(sections),
                parent_section_id=None,
                title=title,
                level=1,
                heading_path=tuple(chunk.heading_path),
                chunk_seq_from=entry.seq,
                chunk_seq_to=entry.seq,
                page_from=chunk.page,
                page_to=chunk.page,
                element_counts={"table": 1},
            )
    now = datetime.now(timezone.utc)
    doc = Document(
        document_id="doc-test-1",
        sha256="a" * 64,
        component_code="005100100002",
        source_name="logic_ic.pdf",
        source_path=tmp_path / "logic_ic.pdf",
        source_type="application/pdf",
        status=DocumentStatus.READY,
        chunks_path=chunks_path,
        created_at=now,
        updated_at=now,
    )
    catalog = DocumentCatalog(
        document_id=doc.document_id,
        fingerprint="1234567890abcdef",
        chunks_path=chunks_path,
        entries=entries,
        sections=list(sections.values()),
    )
    return doc, catalog


def test_classify_section_domain_separates_abs_max_and_electrical() -> None:
    assert (
        classify_section_domain(["6 Specifications", "6.1 Absolute Maximum Ratings"])
        is SectionDomain.ABSOLUTE_MAX_RATINGS
    )
    assert (
        classify_section_domain(["6 Specifications", "6.3 Recommended Operating Conditions"])
        is SectionDomain.RECOMMENDED_OPERATING
    )
    assert (
        classify_section_domain(["6 Specifications", "6.5 Electrical Characteristics"])
        is SectionDomain.ELECTRICAL_CHARACTERISTICS
    )
    assert (
        classify_section_domain(["8.1.1.7 Input and Output Capacitor Requirements"])
        is SectionDomain.APPLICATION_NOTES
    )


def test_unit_normalization_and_expression_preservation() -> None:
    registry = ProfileRegistry()
    v_spec = registry.get_spec("supply_voltage_operating")
    assert v_spec is not None
    v_type, norm, warnings = parse_and_normalize_values(
        RawParameterValues(min="2700", max="5500", unit="mV"), v_spec
    )
    assert v_type is ValueType.RANGE
    assert norm.min == 2.7
    assert norm.max == 5.5
    assert norm.unit == "V"
    assert warnings == []

    voh_spec = registry.get_spec("voh")
    assert voh_spec is not None
    e_type, e_norm, e_warnings = parse_and_normalize_values(
        RawParameterValues(min="V_CC − 0.1 V", unit="V"), voh_spec
    )
    assert e_type is ValueType.EXPRESSION
    assert e_norm.expression_min == "VCC - 0.1"
    assert e_norm.unit == "V"
    assert e_warnings == []

    r_spec = registry.get_spec("rds_on")
    assert r_spec is not None
    _, r_norm, _ = parse_and_normalize_values(RawParameterValues(max="120", unit="mΩ"), r_spec)
    assert r_norm.max == 0.12
    assert r_norm.unit == "Ohm"


def test_symbol_confusion_and_domain_guardrail_block_vo_hijacking(tmp_path: Path) -> None:
    registry = ProfileRegistry()
    voh_spec = registry.get_spec("voh")
    assert voh_spec is not None
    assert is_symbol_confused("VO", "Output voltage", voh_spec, registry.all_known_symbols())
    assert not is_symbol_confused(
        "VOH", "High-level output voltage", voh_spec, registry.all_known_symbols()
    )

    c_abs = Chunk(
        chunk_id="doc-test-1-c001",
        document_id="doc-test-1",
        element_type=ElementType.TABLE_ROW,
        heading_path=["6.1 Absolute Maximum Ratings"],
        row_text="VO | Output voltage | -0.5 | 5.5 | V",
        text="VO | Output voltage | -0.5 | 5.5 | V",
        retrieval_text="VO Output voltage -0.5 5.5 V",
        page=4,
    )
    c_elec = Chunk(
        chunk_id="doc-test-1-c002",
        document_id="doc-test-1",
        element_type=ElementType.TABLE_ROW,
        heading_path=["6.5 Electrical Characteristics"],
        row_text="VOH | High-level output voltage | IOH = -100 uA | VCC - 0.1 | V",
        text="VOH | High-level output voltage | IOH = -100 uA | VCC - 0.1 | V",
        retrieval_text="VOH High-level output voltage VCC - 0.1 V",
        page=5,
        bbox=BoundingBox(x0=10.0, y0=20.0, x1=200.0, y1=40.0, page_width=612.0, page_height=792.0),
    )
    doc, catalog = _build_catalog(tmp_path, [c_abs, c_elec])

    facts = validate_and_merge_candidates(
        document=doc,
        catalog=catalog,
        specs=[voh_spec],
        known_symbols=registry.all_known_symbols(),
        candidates=[
            # Distractor on page 4 (Abs Max + VO symbol)
            RawCandidateFact(
                parameter_key="voh",
                raw_name="Output voltage",
                raw_symbol="VO",
                section_domain=SectionDomain.ABSOLUTE_MAX_RATINGS,
                status=ExtractionStatus.FOUND,
                value_max="5.5",
                raw_unit="V",
                evidence_chunk_ids=["doc-test-1-c001"],
            ),
            # Fabricated chunk_id must be rejected
            RawCandidateFact(
                parameter_key="voh",
                raw_name="High-level output voltage",
                raw_symbol="VOH",
                section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
                status=ExtractionStatus.FOUND,
                value_min="3.0",
                raw_unit="V",
                evidence_chunk_ids=["non-existent-chunk"],
            ),
            # True VOH on page 5
            RawCandidateFact(
                parameter_key="voh",
                raw_name="High-level output voltage",
                raw_symbol="VOH",
                section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
                status=ExtractionStatus.FOUND,
                value_min="VCC - 0.1",
                raw_unit="V",
                conditions={"IOH": "-100 uA"},
                evidence_chunk_ids=["doc-test-1-c002"],
            ),
        ],
    )
    assert len(facts) == 1
    assert facts[0].status is ExtractionStatus.FOUND
    assert facts[0].normalized_values.expression_min == "VCC - 0.1"
    assert facts[0].evidence[0].chunk_id == "doc-test-1-c002"
    assert facts[0].evidence[0].page == 5


def test_extract_json_object_strips_think_tags() -> None:
    raw = (
        '<think>let me inspect {"ignored": true}</think>\n'
        '{"candidates": [{"parameter_key": "voh"}]}'
    )
    parsed = extract_json_object(raw)
    assert parsed == {"candidates": [{"parameter_key": "voh"}]}


def _truncation_transport() -> httpx.MockTransport:
    """Always answer with finish_reason=length (truncated JSON)."""

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "finish_reason": "length",
                        "message": {
                            "content": '{"candidates": [{"parameter_key": "voh", "sta',
                        },
                    }
                ]
            },
        )

    return httpx.MockTransport(handler)


@pytest.mark.asyncio
async def test_client_raises_truncated_error_and_retries_then_fails() -> None:
    """finish_reason=length must not be parsed as partial JSON; retries exhaust
    and surface LLMOutputTruncatedError instead of silently returning []."""
    from datasheet_agent.extraction.extractor import (
        LLMOutputTruncatedError,
        OpenAICompatibleExtractionClient,
    )

    client = OpenAICompatibleExtractionClient(
        base_url="http://llm.test/v1",
        api_key="k",
        model="m",
        max_retries=1,
        retry_base_seconds=0.01,
        transport=_truncation_transport(),
    )
    try:
        with pytest.raises(RuntimeError, match="LLMOutputTruncatedError") as exc_info:
            await client.complete_json("system", "user")
        assert isinstance(exc_info.value.__cause__, LLMOutputTruncatedError)
    finally:
        await client.close()


@pytest.mark.asyncio
async def test_client_succeeds_after_truncated_first_attempt() -> None:
    """First attempt truncated, second attempt complete: retry path must win."""
    from datasheet_agent.extraction.extractor import (
        OpenAICompatibleExtractionClient,
    )

    calls: list[dict[str, object]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(json.loads(request.content.decode("utf-8")))
        if len(calls) == 1:
            payload = {
                "choices": [
                    {
                        "finish_reason": "length",
                        "message": {"content": '{"candidates": [{"parameter_k'},
                    }
                ]
            }
        else:
            payload = {
                "choices": [
                    {
                        "finish_reason": "stop",
                        "message": {
                            "content": (
                                '{"candidates": [{"parameter_key": "vgs_th",'
                                ' "status": "found", "value_max": "1.5"}]}'
                            )
                        },
                    }
                ]
            }
        return httpx.Response(200, json=payload)

    client = OpenAICompatibleExtractionClient(
        base_url="http://llm.test/v1",
        api_key="k",
        model="m",
        max_retries=2,
        retry_base_seconds=0.01,
        transport=httpx.MockTransport(handler),
    )
    try:
        result = await client.complete_json("system", "user")
        assert result["candidates"][0]["parameter_key"] == "vgs_th"
        # The retry must carry the truncation-correction instruction and the
        # doubled max_tokens budget.
        assert len(calls) == 2
        assert calls[1]["max_tokens"] > calls[0]["max_tokens"]
        assert any("截断" in str(m.get("content")) for m in calls[1]["messages"])
    finally:
        await client.close()


def test_classify_section_domain_handles_dotted_headers_and_cross_page_tables() -> None:
    assert (
        classify_section_domain(
            ["P-Channel 30-V MOSFET"],
            column_headers=[
                "PARAMETER",
                "SYMBOL",
                "TEST CONDITIONS",
                "MIN.",
                "TYP.",
                "MAX.",
                "UNIT",
            ],
        )
        is SectionDomain.ELECTRICAL_CHARACTERISTICS
    )
    assert (
        classify_section_domain(["On Characteristics (Note 3)"])
        is SectionDomain.ELECTRICAL_CHARACTERISTICS
    )
    assert (
        classify_section_domain(
            ["Absolute Maximum Ratings"],
            column_headers=["Parameter", "Symbol", "Condition", "Min", "Typ", "Max", "Unit"],
        )
        is SectionDomain.ELECTRICAL_CHARACTERISTICS
    )


def test_normalizer_handles_commas_inequalities_plus_minus_and_negative_mosfet() -> None:
    registry = ProfileRegistry()
    f_spec = registry.get_spec("nominal_frequency")
    c0_spec = registry.get_spec("shunt_capacitance")
    vgs_spec = registry.get_spec("vgs_max")
    vth_spec = registry.get_spec("vgs_th")
    assert f_spec and c0_spec and vgs_spec and vth_spec

    _, f_norm, f_warn = parse_and_normalize_values(
        RawParameterValues(nominal="20,000,000", unit="Hz"), f_spec
    )
    assert f_norm.nominal == 2.0e7
    assert f_warn == []

    _, c0_norm, c0_warn = parse_and_normalize_values(
        RawParameterValues(nominal="<7pF"), c0_spec
    )
    assert c0_norm.max == 7e-12
    assert c0_norm.nominal is None
    assert c0_warn == []

    _, vgs_norm, vgs_warn = parse_and_normalize_values(
        RawParameterValues(nominal="±20", unit="V"), vgs_spec
    )
    assert vgs_norm.min == -20.0
    assert vgs_norm.max == 20.0
    assert vgs_warn == []

    _, vth_norm, vth_warn = parse_and_normalize_values(
        RawParameterValues(min="-1.0", typ="-1.5", max="-2.5", unit="V"), vth_spec
    )
    assert (vth_norm.min, vth_norm.typ, vth_norm.max) == (-1.0, -1.5, -2.5)
    assert vth_warn == []


def test_normalizer_rejects_vendor_unit_typo_dimension_mismatch(tmp_path: Path) -> None:
    registry = ProfileRegistry()
    vil_spec = registry.get_spec("vil")
    assert vil_spec is not None
    c1 = Chunk(
        chunk_id="doc-test-1-c101",
        document_id="doc-test-1",
        element_type=ElementType.TABLE_ROW,
        heading_path=["Recommended Operating Conditions"],
        row_text="VIL | -0.5 | 0.3*VCC | mA",
        text="VIL | -0.5 | 0.3*VCC | mA",
        retrieval_text="VIL -0.5 0.3*VCC mA",
        page=4,
    )
    c2 = Chunk(
        chunk_id="doc-test-1-c102",
        document_id="doc-test-1",
        element_type=ElementType.TABLE_ROW,
        heading_path=["DC Electrical Characteristics"],
        row_text="VIL | 0.3VCC | V",
        text="VIL | 0.3VCC | V",
        retrieval_text="VIL 0.3VCC V",
        page=5,
    )
    doc, catalog = _build_catalog(tmp_path, [c1, c2])
    facts = validate_and_merge_candidates(
        document=doc,
        catalog=catalog,
        specs=[vil_spec],
        known_symbols=registry.all_known_symbols(),
        candidates=[
            RawCandidateFact(
                parameter_key="vil",
                raw_symbol="VIL",
                section_domain=SectionDomain.RECOMMENDED_OPERATING,
                status=ExtractionStatus.FOUND,
                value_max="0.3 * VCC",
                raw_unit="mA",
                evidence_chunk_ids=["doc-test-1-c101"],
            ),
            RawCandidateFact(
                parameter_key="vil",
                raw_symbol="VIL",
                section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
                status=ExtractionStatus.FOUND,
                value_max="0.3VCC",
                raw_unit="V",
                evidence_chunk_ids=["doc-test-1-c102"],
            ),
        ],
    )
    assert len(facts) == 1
    assert facts[0].normalized_values.expression_max == "0.3 * VCC"
    assert facts[0].evidence[0].chunk_id == "doc-test-1-c102"


@pytest.mark.asyncio
async def test_extractor_splits_truncated_batch_and_recovers() -> None:
    from datasheet_agent.extraction.extractor import (
        LLMOutputTruncatedError,
        LLMParameterExtractor,
    )
    from datasheet_agent.extraction.locator import CandidateBatch, CandidateBlock

    class _SplittingClient:
        def __init__(self) -> None:
            self.calls = 0

        async def complete_json(self, _system: str, user_prompt: str) -> dict[str, object]:
            self.calls += 1
            if "chunk-1" in user_prompt and "chunk-2" in user_prompt:
                raise RuntimeError("truncated") from LLMOutputTruncatedError("length")
            if "chunk-1" in user_prompt:
                return {
                    "candidates": [
                        {
                            "parameter_key": "vgs_th",
                            "status": "found",
                            "value_max": "-2.0",
                            "raw_unit": "V",
                            "evidence_chunk_ids": ["chunk-1"],
                        }
                    ]
                }
            return {"candidates": []}

        async def close(self) -> None:
            return None

    registry = ProfileRegistry()
    spec = registry.get_spec("vgs_th")
    assert spec is not None
    batch = CandidateBatch(
        section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
        blocks=(
            CandidateBlock(
                chunk_id="chunk-1",
                page=2,
                section_id="s1",
                section_title="Static",
                section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
                element_type="table_row",
                text="VGS(th) | -1 | -1.5 | -2 | V",
            ),
            CandidateBlock(
                chunk_id="chunk-2",
                page=2,
                section_id="s1",
                section_title="Static",
                section_domain=SectionDomain.ELECTRICAL_CHARACTERISTICS,
                element_type="table_row",
                text="IDSS | -0.1 | -1 | uA",
            ),
        ),
        target_parameter_keys=("vgs_th",),
    )
    client = _SplittingClient()
    extractor = LLMParameterExtractor(client)
    candidates = await extractor.extract_batches(
        document_name="bso301sp.pdf",
        batches=[batch],
        specs=[spec],
    )
    assert client.calls == 3
    assert len(candidates) == 1
    assert candidates[0].value_max == "-2.0"
