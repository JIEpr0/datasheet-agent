import pytest

from datasheet_agent.agent.review_derivation import (
    DerivedFinding,
    derived_item,
    direct_intersection,
    intersection,
)
from datasheet_agent.agent.review_models import Item
from datasheet_agent.agent.review_planning import ComparisonTask


def source(ident, low, high):
    return Item(
        id=ident,
        target=ident,
        document_ids=[ident],
        question="recommended supply",
        status="supported",
        fact=f"{low}–{high} V",
        evidence_ids=[ident + ":c1"],
    )


def interval(ident, low, high, unit="V", scope="recommended single supply"):
    return {
        "lower": {"item_id": ident, "value": str(low), "quote": f"{low}–{high} V"},
        "upper": {"item_id": ident, "value": str(high), "quote": f"{low}–{high} V"},
        "unit": unit,
        "scope": scope,
    }


def make_finding(intervals=None):
    return DerivedFinding(
        task_id="common",
        status="supported",
        operation="interval_intersection",
        source_item_ids=["a", "b"],
        conclusion="",
        conditions=[],
        intervals=intervals or [interval("a", 4, 36), interval("b", 4.5, 36)],
    )


def test_common_range_is_computed_and_bound_to_both_sources():
    task = ComparisonTask(id="common", question="common supply?", field_ids=["a", "b"])
    item = derived_item(task, [source("a", 4, 36), source("b", 4.5, 36)], make_finding())
    assert item.status == "supported"
    assert "4.5–36 V" in item.conclusion
    assert item.evidence_ids == ["a:c1", "b:c1"]
    assert item.document_ids == ["a", "b"]


@pytest.mark.parametrize("change", ["forged_number", "foreign_id", "unit", "scope"])
def test_invalid_or_incompatible_operands_do_not_produce_supported_conclusion(change):
    finding = make_finding()
    if change == "forged_number":
        finding.intervals[0].lower.value = "1"
    elif change == "foreign_id":
        finding.intervals[0].lower.item_id = "c"
    elif change == "unit":
        finding.intervals[0].unit = "mV"
    else:
        finding.intervals[0].scope = "absolute maximum"
    task = ComparisonTask(id="common", question="q", field_ids=["a", "b"])
    item = derived_item(task, [source("a", 4, 36), source("b", 4.5, 36)], finding)
    assert item.status == "ambiguous" and not item.evidence_ids


def test_empty_intersection_and_unconfirmed_premise():
    finding = make_finding([interval("a", 1, 2), interval("b", 3, 4)])
    sources = {"a": source("a", 1, 2), "b": source("b", 3, 4)}
    assert "没有共同交集" in intersection(finding.intervals, sources)
    sources["b"].status = "ambiguous"
    task = ComparisonTask(id="common", question="q", field_ids=["a", "b"])
    assert derived_item(task, list(sources.values()), finding).status == "ambiguous"


@pytest.mark.parametrize(
    "question",
    [
        "intersection of operating ranges",
        "What single-supply voltage interval is common to both recommended operating ranges?",
        "common operating range",
    ],
)
def test_explicit_min_max_intersection_needs_no_model_to_transcribe_operands(question):
    sources = []
    for doc, low in [("a", "4"), ("b", "4.5")]:
        for role, value in [("minimum", low), ("maximum", "36")]:
            sources.append(
                Item(
                    id=f"{doc}:{role}",
                    target=doc,
                    document_ids=[doc],
                    question=f"{role} recommended single supply, not absolute maximum ratings",
                    status="supported",
                    fact=f"{value} V ({role})",
                    conditions=["Single supply"],
                    evidence_ids=[doc + ":c"],
                )
            )
    task = ComparisonTask(
        id="intersection",
        question=question,
        field_ids=[i.id for i in sources],
    )
    finding = direct_intersection(task, sources)
    assert finding is not None
    assert "4.5–36 V" in derived_item(task, sources, finding).conclusion
    sources[-1].conditions = ["TA=85 °C"]
    assert direct_intersection(task, sources) is None


def test_direct_interval_keeps_unicode_negative_sign():
    sources = [source("a", "−40", 85), source("b", "−20", 125)]
    task = ComparisonTask(id="overlap", question="range overlap", field_ids=["a", "b"])
    finding = direct_intersection(task, sources)
    assert finding is not None
    assert "-20–85 V" in derived_item(task, sources, finding).conclusion
