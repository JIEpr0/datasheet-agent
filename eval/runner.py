"""参数抽取评测评分器（runner）。

读取黄金评测集（golden_extraction_dataset.yaml），按用例执行抽取/对比请求，
与标准答案逐项比对打分，输出分数报告与诊断明细。

用法：
    uv run python eval/runner.py --split tuning --run-name tuning-r1
    uv run python eval/runner.py --split test --run-name test-blind
    uv run python eval/runner.py --run-name all      # 全量
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

import httpx
import yaml

# ---------------------------------------------------------------------------
# 路径与常量
# ---------------------------------------------------------------------------

EVAL_DIR = Path(__file__).resolve().parent
DATASET_PATH = EVAL_DIR / "golden_extraction_dataset.yaml"
ANS_ROOT = EVAL_DIR / "ans"
BASE_URL = "http://127.0.0.1:8001"

NUM_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?$")
THOUSANDS_RE = re.compile(r"(?<=\d),(?=\d{3}\b)")
INEQ_PREFIX_RE = re.compile(r"^\s*(<=|>=|<|>|≤|≥)\s*")
PLUS_MINUS_RE = re.compile(r"^\s*(?:±|\+/-)\s*(\d+(?:\.\d+)?)\s*$")

# 相对容差（方案 §4.1）
REL_TOL = 1e-4

# 严格/松弛匹配的条件命中率下限（方案 §4.2）
STRICT_COND_THRESHOLD = 0.80
RELAXED_COND_THRESHOLD = 0.50

# 电源变量别名 → 逻辑符号（跨文档对比用；A/B 侧不合并）
POWER_ALIAS = {
    "VCC": "V_SUPPLY",
    "VDD": "V_SUPPLY",
    "AVDD": "V_SUPPLY",
    "VCCA": "V_SUPPLY_A",
    "VCC(A)": "V_SUPPLY_A",
    "VREF1": "V_SUPPLY_A",
    "VCCB": "V_SUPPLY_B",
    "VCC(B)": "V_SUPPLY_B",
    "VREF2": "V_SUPPLY_B",
}

PROSE_CONDITION_KEYS = {"note", "notes", "description", "remark", "comment", "statement"}

TEXT_SYNONYMS = {
    "FUNDAMENTAL MODE": "FUNDAMENTAL",
    "基频": "FUNDAMENTAL",
    "陶瓷": "CERAMIC",
    "CERAMIC TUBE": "CERAMIC",
    "CERAMIC TUBE CURRENT FUSE": "CERAMIC",
}

COND_KEY_GROUPS: dict[str, set[str]] = {
    "TA": {"TA", "TAMB", "T_AMB", "T_A", "TEMP", "TEMPERATURE"},
    "TJ": {"TJ", "T_J"},
    "TC": {"TC", "T_C"},
    "ID": {"ID", "IDS", "I_D", "I_DS"},
    "IO": {"IO", "IOH", "IOL", "I_O", "I_OH", "I_OL"},
    "VCC": {"VCC", "VDD", "AVDD", "VS", "V_CC", "V_DD"},
    "VCCA": {"VCCA", "VCC(A)", "VREF1"},
    "VCCB": {"VCCB", "VCC(B)", "VREF2"},
    "SIDE": {"SIDE", "PIN", "PINS", "CHANNEL", "PORT", "BUS", "TERMINAL"},
}


class EvalError(Exception):
    pass


# ---------------------------------------------------------------------------
# 数值、单位与表达式等价（方案 §4.1）
# ---------------------------------------------------------------------------


def _clean_num_str(raw: str) -> str:
    s = raw.strip()
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = THOUSANDS_RE.sub("", s)
    s = INEQ_PREFIX_RE.sub("", s)
    return s.strip()


def _norm_unit(unit: str | None) -> str | None:
    if unit is None:
        return None
    u = unit.strip()
    if not u:
        return None
    u_compact = u.replace(" ", "")
    if u_compact in {"MΩ", "Mω", "MOhm", "MOhms"}:
        return "MEGOHM"
    up = (
        u_compact.upper()
        .replace("℃", "C")
        .replace("°C", "C")
        .replace("DEGC", "C")
        .replace("Ω", "OHM")
        .replace("ω", "OHM")
        .replace("µ", "U")
        .replace("μ", "U")
    )
    if up == "OHMS":
        return "OHM"
    return up


def _to_base(value: float, unit: str | None, canonical_unit: str | None = None) -> float | None:
    """把数值从原文单位换算到基准单位（canonical_unit）。"""
    u = _norm_unit(unit)
    if u is None:
        return value
    cu = _norm_unit(canonical_unit)
    if cu == "C" and u == "C":
        return value
    if cu == "C" and u == "K":
        return value - 273.15
    conv = {
        "KV": 1e3,
        "V": 1.0,
        "MV": 1e-3,
        "UV": 1e-6,
        "KA": 1e3,
        "A": 1.0,
        "MA": 1e-3,
        "UA": 1e-6,
        "NA": 1e-9,
        "PA": 1e-12,
        "OHM": 1.0,
        "MOHM": 1e-3,
        "MILLIOHM": 1e-3,
        "KOHM": 1e3,
        "MEGOHM": 1e6,
        "F": 1.0,
        "MF": 1e-3,
        "UF": 1e-6,
        "NF": 1e-9,
        "PF": 1e-12,
        "HZ": 1.0,
        "KHZ": 1e3,
        "MHZ": 1e6,
        "GHZ": 1e9,
        "S": 1.0,
        "SEC": 1.0,
        "MS": 1e-3,
        "US": 1e-6,
        "NS": 1e-9,
        "PS": 1e-12,
        "C": 1.0,
        "MC": 1e-3,
        "UC": 1e-6,
        "NC": 1e-9,
        "PC": 1e-12,
        "W": 1.0,
        "MW": 1e-3,
        "UW": 1e-6,
        "%": 1.0,
        "PPM": 1e-4,
        "DB": 1.0,
    }
    factor = conv.get(u)
    if factor is None:
        return None
    return value * factor


def _norm_expr(expr: str) -> str:
    """表达式规范化：去空白/全角/乘号统一/补全隐式乘号/去前导正号与尾部单位。"""
    s = expr.strip()
    s = s.replace("×", "*").replace("·", "*").replace("−", "-").replace("–", "-").replace("—", "-")
    # 去掉 LaTeX 花括号、反斜杠与下划线（V_{CC} -> VCC, V_CC -> VCC）
    s = s.replace("\\", "").replace("{", "").replace("}", "")
    s = re.sub(r"\b([VI])_([A-Za-z0-9()]+)", r"\1\2", s)
    # 剥离尾随孤立单位词（如 "VCC - 0.1 V" -> "VCC - 0.1"）
    s = re.sub(r"\s+(?:V|mV|A|mA|uA|µA|Ohm|Ω|Hz|s)$", "", s, flags=re.IGNORECASE)
    # 数字与变量间的 x/X 统一为 *（如 "0.3 x VCC" -> "0.3*VCC"）
    s = re.sub(r"(?<=[\d.])\s*[xX]\s*(?=[A-Za-z])", "*", s)
    # 去空白与前导正号
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"^\+", "", s)
    # 补全隐式乘法（如 "0.3VCC" -> "0.3*VCC", "0.25VCC(A)" -> "0.25*VCC(A)"）
    s = re.sub(r"(?<=\d)(?=[A-Za-z])", "*", s)
    return s.upper()


def _expr_affine(expr: str) -> tuple[str | None, float, float] | None:
    """把线性表达式解析为 (变量名, 系数, 常数)，支持 VCC(A)/VREF1/0.3VCC 等。"""
    e = _norm_expr(expr)
    var_pat = r"[A-Z][A-Z0-9_()]*?"
    m = re.match(rf"^({var_pat})$", e)
    if m:
        return (m.group(1), 1.0, 0.0)
    m = re.match(rf"^([+-]?(?:\d+(?:\.\d+)?|\.\d+))\*({var_pat})$", e)
    if m:
        return (m.group(2), float(m.group(1)), 0.0)
    m = re.match(rf"^({var_pat})\*([+-]?(?:\d+(?:\.\d+)?|\.\d+))$", e)
    if m:
        return (m.group(1), float(m.group(2)), 0.0)
    m = re.match(r"^([+-]?(?:\d+(?:\.\d+)?|\.\d+))$", e)
    if m:
        return (None, 0.0, float(m.group(1)))
    m = re.match(rf"^([+-]?(?:\d+(?:\.\d+)?|\.\d+))\*({var_pat})([+-](?:\d+(?:\.\d+)?|\.\d+))$", e)
    if m:
        return (m.group(2), float(m.group(1)), float(m.group(3)))
    m = re.match(rf"^({var_pat})([+-](?:\d+(?:\.\d+)?|\.\d+))$", e)
    if m:
        return (m.group(1), 1.0, float(m.group(2)))
    return None


def expr_equivalent(a: str, b: str, *, alias_power_rails: bool = False) -> bool:
    """判断两个表达式是否代数等价（支持系数/常数容差与可选电源别名归一化）。"""
    fa, fb = _expr_affine(a), _expr_affine(b)
    if fa is None or fb is None:
        return _norm_expr(a) == _norm_expr(b)
    va, vb = fa[0], fb[0]
    if alias_power_rails:
        va = POWER_ALIAS.get(va, va) if va else None
        vb = POWER_ALIAS.get(vb, vb) if vb else None
    if va != vb:
        return False
    return abs(fa[1] - fb[1]) <= REL_TOL and abs(fa[2] - fb[2]) <= REL_TOL


def num_eq(pred: float | None, gold: float | None) -> bool:
    """数值等价（相对容差 + 符号硬约束）。"""
    if pred is None and gold is None:
        return True
    if pred is None or gold is None:
        return False
    if gold == 0:
        return abs(pred) <= 1e-15
    if (pred < 0) != (gold < 0):
        return False
    return abs(pred - gold) <= max(REL_TOL * abs(gold), 1e-15)


def _text_equivalent(pred: str, gold: str) -> bool:
    ps = re.sub(r"\s+", " ", pred.strip()).upper()
    gs = re.sub(r"\s+", " ", gold.strip()).upper()
    ps = TEXT_SYNONYMS.get(ps, ps)
    gs = TEXT_SYNONYMS.get(gs, gs)
    if ps == gs:
        return True
    # 如 "Ceramic Tube Current Fuse" 匹配 "Ceramic"
    if gs in ps and len(gs) >= 4:
        return True
    return False


def _extract_pred_slot(
    pred: dict[str, Any], slot: str, canonical_unit: str | None
) -> tuple[float | None, str | None]:
    """从 ExtractedParameterFact 中优先取 normalized_values，兜底取 raw_values。"""
    nv = pred.get("normalized_values") or {}
    rv = pred.get("raw_values") or {}

    if nv.get(slot) is not None:
        try:
            return float(nv[slot]), None
        except (TypeError, ValueError):
            pass

    nv_expr = nv.get(f"expression_{slot}")
    if nv_expr is not None and str(nv_expr).strip():
        text = str(nv_expr).strip()
        cleaned = _clean_num_str(text)
        if NUM_RE.match(cleaned):
            base = _to_base(float(cleaned), nv.get("unit") or rv.get("unit"), canonical_unit)
            if base is not None:
                return base, None
        return None, text

    raw_val = rv.get(slot)
    if raw_val is not None and str(raw_val).strip():
        text = str(raw_val).strip()
        cleaned = _clean_num_str(text)
        if NUM_RE.match(cleaned):
            base = _to_base(float(cleaned), rv.get("unit"), canonical_unit)
            if base is not None:
                return base, None
        return None, text

    return None, None


def _expand_pred_symmetric_nominal(
    pred: dict[str, Any], canonical_unit: str | None
) -> tuple[float | None, float | None]:
    """若后端未展开 nominal='±20'，在此兼容解析出 (-20, +20)。"""
    rv = pred.get("raw_values") or {}
    nom = rv.get("nominal")
    if not nom:
        return None, None
    m = PLUS_MINUS_RE.match(str(nom))
    if not m:
        return None, None
    val = _to_base(float(m.group(1)), rv.get("unit"), canonical_unit)
    if val is None:
        return None, None
    return -abs(val), abs(val)


def record_val_score(
    pred: dict[str, Any], gold: dict[str, Any], canonical_unit: str | None
) -> bool:
    """s_val：所有非空核心限定列通过等价校验，且显式空列无误填。"""
    sym_min, sym_max = _expand_pred_symmetric_nominal(pred, canonical_unit)
    for slot in ("min", "typ", "max", "nominal"):
        g_norm = gold.get(f"normalized_{slot}")
        g_expr = gold.get(f"expression_{slot}")
        g_raw = gold.get(f"raw_{slot}")
        gold_explicit_null = (
            (f"raw_{slot}" in gold and gold[f"raw_{slot}"] is None)
            or (f"normalized_{slot}" in gold and gold[f"normalized_{slot}"] is None)
        )

        p_num, p_expr = _extract_pred_slot(pred, slot, canonical_unit)
        if p_num is None and p_expr is None:
            if slot == "min" and sym_min is not None:
                p_num = sym_min
            elif slot == "max" and sym_max is not None:
                p_num = sym_max

        # 黄金未声明此槽位
        if g_norm is None and g_expr is None and g_raw is None:
            if gold_explicit_null and (p_num is not None or p_expr is not None):
                return False  # 显式空列误填（如 Vishay Typ='-', VOH Max='-'）
            continue

        # 黄金要求有值但预测为空
        if p_num is None and p_expr is None:
            # 容忍：gold 在 nominal 写了如 "47 || 10 || 10" 或 "125V/250V" 同时还有 min/max 时，
            # 仅当该槽位是数值或唯一核心槽位时硬卡
            if slot == "nominal" and (
                gold.get("normalized_min") is not None or gold.get("normalized_max") is not None
            ):
                continue
            return False

        # 1. 数值对比（优先 normalized_slot）
        if g_norm is not None:
            if p_num is None:
                return False
            if not num_eq(p_num, float(g_norm)):
                return False
            continue

        # 2. 表达式对比（真正调用 expr_equivalent!）
        if g_expr is not None:
            target_p = p_expr if p_expr is not None else str(p_num)
            if not expr_equivalent(target_p, str(g_expr)):
                return False
            continue

        # 3. 纯 raw 槽位（文本/枚举/特殊组合如 "47 || 10 || 10"）
        g_str = str(g_raw).strip()
        cleaned_g = _clean_num_str(g_str)
        if NUM_RE.match(cleaned_g) and p_num is not None:
            g_base = _to_base(float(cleaned_g), gold.get("raw_unit"), canonical_unit)
            if g_base is not None and num_eq(p_num, g_base):
                continue
        target_p = p_expr if p_expr is not None else str(p_num)
        if gold.get("value_type") == "expression":
            if not expr_equivalent(target_p, g_str):
                return False
        elif (
            not _text_equivalent(target_p, g_str)
            and re.sub(r"\s+", "", target_p).upper() != re.sub(r"\s+", "", g_str).upper()
        ):
            return False
    return True


def record_unit_score(pred: dict[str, Any], canonical_unit: str | None) -> bool:
    if not canonical_unit:
        return True
    nv = pred.get("normalized_values") or {}
    rv = pred.get("raw_values") or {}
    nu = nv.get("unit") or rv.get("unit")
    if nu is None:
        # 仅当纯表达式且无数值时放行空单位
        has_num = any(nv.get(s) is not None for s in ("min", "typ", "max", "nominal"))
        return not has_num
    return _norm_unit(str(nu)) == _norm_unit(canonical_unit)


def _canon_cond_key(key: str) -> str:
    k = re.sub(r"\s+", "", key).upper()
    for canon, members in COND_KEY_GROUPS.items():
        if k in members:
            return canon
    return k


def _norm_cond_value(val: str) -> str:
    s = val.strip()
    s = s.replace("℃", "C").replace("°C", "C").replace("°", "")
    s = s.replace("µ", "u").replace("μ", "u").replace("Ω", "Ohm")
    s = s.replace("−", "-").replace("–", "-").replace("—", "-")
    s = re.sub(r"\bto\b", "~", s, flags=re.IGNORECASE)
    s = re.sub(r"[-_/]+", " ", s)
    s = re.sub(r"\s+", "", s)
    return s.upper()


def _side_matches(gold_side: str, pred_text: str) -> bool:
    gs = _norm_cond_value(gold_side)
    pt = pred_text.upper()
    pt_compact = _norm_cond_value(pred_text)
    if gs in pt_compact:
        return True
    if "ASIDE" in gs:
        a_tokens = ("A-SIDE", "A SIDE", "SIDE A", "SDAA", "SDA_A", "SCLA", "SCL_A", "VCCA", "VREF1")
        return any(tok in pt for tok in a_tokens)
    if "BSIDE" in gs:
        b_tokens = ("B-SIDE", "B SIDE", "SIDE B", "SDAB", "SDA_B", "SCLB", "SCL_B", "VCCB", "VREF2")
        return any(tok in pt for tok in b_tokens)
    if gs == "EN":
        return "EN" in pt
    return False


def condition_score(pred: dict[str, Any], gold_conds: dict[str, str]) -> float:
    """s_cond：黄金关键条件槽位命中率（散文类 key 不计入分母，兼容连字符/单位/同义键）。"""
    if not gold_conds:
        return 1.0
    slots = {k: v for k, v in gold_conds.items() if k.lower() not in PROSE_CONDITION_KEYS}
    if not slots:
        return 1.0

    pred_conds = pred.get("conditions") or {}
    raw_cond = str(pred.get("raw_condition_text") or "")
    combined_pred_text = " ".join(
        [raw_cond, *(f"{k}={v}" for k, v in pred_conds.items()), str(pred.get("raw_name") or "")]
    )
    combined_compact = _norm_cond_value(combined_pred_text)

    hit = 0
    for gk, gv in slots.items():
        gk_canon = _canon_cond_key(gk)
        gv_str = str(gv)
        gv_norm = _norm_cond_value(gv_str)

        if gk_canon == "SIDE":
            if _side_matches(gv_str, combined_pred_text):
                hit += 1
            continue

        matched = False
        for pk, pv in pred_conds.items():
            pk_canon = _canon_cond_key(pk)
            if pk_canon == gk_canon or gk_canon[:3] == pk_canon[:3]:
                pv_norm = _norm_cond_value(str(pv))
                if gv_norm in pv_norm or pv_norm in gv_norm:
                    matched = True
                    break
        if not matched:
            if gv_norm and gv_norm in combined_compact:
                matched = True
            else:
                # 兜底：若条件值含 "or" 或 "/"，命中任一关键数值段即可
                raw_parts = re.split(r"\bor\b|/", gv_str, flags=re.IGNORECASE)
                parts = [p.strip() for p in raw_parts if p.strip()]
                if len(parts) > 1 and any(_norm_cond_value(p) in combined_compact for p in parts):
                    matched = True
        if matched:
            hit += 1
    return hit / len(slots)


def mpn_score(pred_mpn: list[str] | None, gold_mpn: list[str] | None) -> bool:
    if not gold_mpn:
        return True
    if not pred_mpn:
        return True
    gold_upper = [m.strip().upper() for m in gold_mpn if m.strip()]
    pred_upper = [m.strip().upper() for m in pred_mpn if m.strip()]
    for pm in pred_upper:
        for gm in gold_upper:
            if pm == gm or pm.startswith(gm) or gm.startswith(pm):
                return True
    return False


def domain_score(
    pred_domain: str | None,
    allowed: list[str] | None,
    excluded: list[str] | None = None,
) -> bool:
    if not pred_domain:
        return True
    if excluded and pred_domain in excluded:
        return False
    if allowed and pred_domain not in allowed:
        return False
    return True


def record_similarity(
    pred: dict[str, Any],
    gold: dict[str, Any],
    canonical_unit: str | None,
    expected_domains: list[str] | None = None,
) -> dict[str, Any]:
    """按方案 §4.2 计算单条记录的分项得分与匹配等级。"""
    s_val = record_val_score(pred, gold, canonical_unit)
    s_unit = record_unit_score(pred, canonical_unit)
    s_cond = condition_score(pred, gold.get("key_conditions") or {})
    s_mpn = mpn_score(pred.get("applicable_mpn"), gold.get("applicable_mpn"))
    s_domain = domain_score(
        pred.get("section_domain"),
        expected_domains or gold.get("allowed_domains"),
        gold.get("excluded_domains"),
    )
    sim = (
        0.45 * int(s_val)
        + 0.15 * int(s_unit)
        + 0.25 * s_cond
        + 0.10 * int(s_domain)
        + 0.05 * int(s_mpn)
    )
    strict = s_val and s_unit and s_mpn and s_domain and s_cond >= STRICT_COND_THRESHOLD
    relaxed = s_val and s_unit and s_cond >= RELAXED_COND_THRESHOLD
    return {
        "similarity": round(sim, 4),
        "s_val": s_val,
        "s_unit": s_unit,
        "s_cond": round(s_cond, 3),
        "s_mpn": s_mpn,
        "s_domain": s_domain,
        "strict_match": strict,
        "relaxed_match": relaxed,
    }


def hungarian_match(
    gold_records: list[dict[str, Any]],
    pred_facts: list[dict[str, Any]],
    canonical_unit: str | None,
    expected_domains: list[str] | None = None,
) -> list[tuple[int, int, dict[str, Any]]]:
    """贪心按相似度降序一对一匹配。"""
    pairs: list[tuple[float, int, int, dict[str, Any]]] = []
    for gi, g in enumerate(gold_records):
        for pi, p in enumerate(pred_facts):
            sim = record_similarity(p, g, canonical_unit, expected_domains=expected_domains)
            pairs.append((sim["similarity"], gi, pi, sim))
    pairs.sort(key=lambda x: -x[0])
    used_g: set[int] = set()
    used_p: set[int] = set()
    matched = []
    for score, gi, pi, detail in pairs:
        if score < 0.3:
            break
        if gi in used_g or pi in used_p:
            continue
        used_g.add(gi)
        used_p.add(pi)
        matched.append((gi, pi, detail))
    return matched


def _fact_snapshot(fact: dict[str, Any]) -> dict[str, Any]:
    """保留精简可诊断快照，方便快速定位错因。"""
    return {
        "domain": fact.get("section_domain"),
        "raw": fact.get("raw_values"),
        "norm": fact.get("normalized_values"),
        "conditions": fact.get("conditions"),
        "raw_condition": (fact.get("raw_condition_text") or "")[:120],
        "warnings": fact.get("warnings") or [],
    }


# ---------------------------------------------------------------------------
# 单文档用例评测
# ---------------------------------------------------------------------------


def eval_single_case(
    case: dict[str, Any],
    doc_map: dict[str, str],
    client: httpx.Client,
    force_refresh: bool,
) -> dict[str, Any]:
    payload = dict((case.get("execution") or {}).get("payload") or {})
    doc_ids = [doc_map.get(da, da) for da in payload.get("document_ids") or []]
    if not doc_ids and payload.get("document_alias"):
        doc_ids = [doc_map.get(payload["document_alias"], payload["document_alias"])]
    payload["document_ids"] = doc_ids
    payload["wait"] = True
    payload["wait_timeout_seconds"] = min(payload.get("wait_timeout_seconds") or 600, 600)
    if force_refresh:
        payload["force_refresh"] = True

    t0 = time.time()
    elapsed = 0.0
    endpoint = (case.get("execution") or {}).get("endpoint") or "/v1/parameter-extractions"
    if not endpoint.startswith("http"):
        endpoint = BASE_URL + endpoint
    try:
        resp = client.post(endpoint, json=payload, timeout=1500)
        elapsed = time.time() - t0
        body = resp.json()
    except Exception as exc:
        return {
            "case_id": case["case_id"],
            "split": case.get("split"),
            "difficulty": case.get("difficulty"),
            "scenario_tags": case.get("scenario_tags") or [],
            "status": "runner_error",
            "error": str(exc),
            "elapsed": round(elapsed, 1),
            "tp": 0,
            "fp": 0,
            "fn": 0,
            "strict_matches": 0,
            "relaxed_matches": 0,
            "gold_found_total": 0,
            "pred_found_total": 0,
            "neg_total": 0,
            "neg_fp": 0,
            "param_results": [],
        }

    status = body.get("status")
    job_id = body.get("job_id")
    poll_rounds = 0
    poll_base = BASE_URL if not endpoint.startswith("http") else endpoint.rsplit("/v1/", 1)[0]
    while status == "running" and job_id and poll_rounds < 90:
        time.sleep(20)
        poll_rounds += 1
        pr = client.get(f"{poll_base}/v1/parameter-extractions/{job_id}", timeout=30)
        body = pr.json()
        status = body.get("status")

    results = body.get("results") or []
    facts_by_doc: dict[str, list[dict[str, Any]]] = {}
    doc_errors: list[str] = []
    doc_warnings: list[str] = list(body.get("warnings") or [])
    for r in results:
        facts_by_doc[r["document_id"]] = r.get("facts") or []
        if r.get("error"):
            doc_errors.append(f"{r['document_id']}: {r['error']}")
        doc_warnings.extend(r.get("warnings") or [])

    param_results = []
    tp = fp = fn = 0
    strict_matches = relaxed_matches = 0
    gold_found_total = pred_found_total = gold_found_matched = 0
    for pk, pv in (case.get("expected_parameters") or {}).items():
        expected_status = pv.get("expected_status")
        pred_facts: list[dict[str, Any]] = []
        for did in doc_ids:
            pred_facts.extend(facts_by_doc.get(did, []))
        pred_found = [f for f in pred_facts if f["parameter_key"] == pk and f["status"] == "found"]

        if expected_status == "found":
            gold_records = pv.get("expected_records") or []
            gold_found_total += len(gold_records)
            pred_found_total += len(pred_found)
            matched = hungarian_match(
                gold_records,
                pred_found,
                pv.get("canonical_unit"),
                expected_domains=pv.get("expected_domains"),
            )
            strict = sum(1 for _, _, s in matched if s["strict_match"])
            relaxed = sum(1 for _, _, s in matched if s["relaxed_match"])
            strict_matches += strict
            relaxed_matches += relaxed
            gold_found_matched += min(len(gold_records), strict)
            if pred_found:
                tp += 1
            else:
                fn += 1
            details = []
            for gi, pi, s in matched:
                entry: dict[str, Any] = {
                    "gold_index": gi,
                    "pred_index": pi,
                    "strict": s["strict_match"],
                    "relaxed": s["relaxed_match"],
                    "similarity": s["similarity"],
                    "s_val": s["s_val"],
                    "s_unit": s["s_unit"],
                    "s_cond": s["s_cond"],
                    "s_domain": s["s_domain"],
                    "s_mpn": s["s_mpn"],
                }
                if not s["strict_match"]:
                    entry["pred_snapshot"] = _fact_snapshot(pred_found[pi])
                details.append(entry)
            param_results.append(
                {
                    "parameter_key": pk,
                    "expected": "found",
                    "pred_records": len(pred_found),
                    "gold_records": len(gold_records),
                    "strict_matches": strict,
                    "relaxed_matches": relaxed,
                    "pass_strict": (
                        strict >= len(gold_records) and len(pred_found) <= len(gold_records) * 2
                    ),
                    "details": details,
                }
            )
        else:  # not_found
            if pred_found:
                fp += 1
                param_results.append(
                    {
                        "parameter_key": pk,
                        "expected": "not_found",
                        "pred_records": len(pred_found),
                        "pass_strict": False,
                        "verdict": "EXTRINSIC_OR_INTRINSIC_HALLUCINATION",
                        "pred_snapshots": [_fact_snapshot(f) for f in pred_found[:3]],
                    }
                )
            else:
                param_results.append(
                    {
                        "parameter_key": pk,
                        "expected": "not_found",
                        "pred_records": 0,
                        "pass_strict": True,
                    }
                )

    total_neg = sum(
        1
        for pv in (case.get("expected_parameters") or {}).values()
        if pv.get("expected_status") == "not_found"
    )
    neg_fp = sum(
        1
        for pr in param_results
        if pr.get("expected") == "not_found" and pr.get("pred_records", 0) > 0
    )

    return {
        "case_id": case["case_id"],
        "split": case.get("split"),
        "difficulty": case.get("difficulty"),
        "scenario_tags": case.get("scenario_tags") or [],
        "status": status,
        "error": body.get("error") or ("; ".join(doc_errors) if doc_errors else None),
        "warnings": list(dict.fromkeys(doc_warnings))[:10],
        "elapsed": round(elapsed, 1),
        "poll_rounds": poll_rounds,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "strict_matches": strict_matches,
        "relaxed_matches": relaxed_matches,
        "gold_found_total": gold_found_total,
        "pred_found_total": pred_found_total,
        "gold_found_matched": gold_found_matched,
        "neg_total": total_neg,
        "neg_fp": neg_fp,
        "param_results": param_results,
    }


# ---------------------------------------------------------------------------
# 多手册对比用例评测
# ---------------------------------------------------------------------------


def eval_multi_case(
    case: dict[str, Any], doc_map: dict[str, str], client: httpx.Client
) -> dict[str, Any]:
    payload = dict((case.get("execution") or {}).get("payload") or {})
    doc_ids = [doc_map.get(da, da) for da in payload.get("document_ids") or []]
    payload["document_ids"] = doc_ids
    payload["auto_extract"] = True

    t0 = time.time()
    elapsed = 0.0
    endpoint = (case.get("execution") or {}).get("endpoint") or "/v1/parameters:compare"
    if not endpoint.startswith("http"):
        endpoint = BASE_URL + endpoint
    try:
        resp = client.post(endpoint, json=payload, timeout=1500)
        elapsed = time.time() - t0
        body = resp.json()
    except Exception as exc:
        return {
            "case_id": case["case_id"],
            "split": case.get("split"),
            "difficulty": case.get("difficulty"),
            "scenario_tags": case.get("scenario_tags") or [],
            "status": "runner_error",
            "error": str(exc),
            "elapsed": round(elapsed, 1),
            "alignment_total": 0,
            "alignment_correct": 0,
            "alignment_accuracy": None,
            "align_results": [],
        }

    rows = body.get("rows") or []
    row_by_key = {r["parameter_key"]: r for r in rows}

    align_results = []
    correct = 0
    for pk, pv in (case.get("expected_alignments") or {}).items():
        expected = pv.get("expected_alignment_status")
        acceptable = {expected, *(pv.get("acceptable_alternate_statuses") or [])}
        row = row_by_key.get(pk) or {}
        actual = row.get("alignment_status")
        ok = actual in acceptable
        if ok:
            correct += 1
        item: dict[str, Any] = {
            "parameter_key": pk,
            "expected": expected,
            "acceptable": sorted(a for a in acceptable if a),
            "actual": actual,
            "pass": ok,
        }
        if not ok:
            item["summary"] = row.get("summary")
            item["cell_summaries"] = {
                c.get("document_id"): c.get("summary_text") for c in (row.get("cells") or [])
            }
        align_results.append(item)

    total = len(case.get("expected_alignments") or {})
    return {
        "case_id": case["case_id"],
        "split": case.get("split"),
        "difficulty": case.get("difficulty"),
        "scenario_tags": case.get("scenario_tags") or [],
        "status": "completed",
        "warnings": body.get("warnings") or [],
        "elapsed": round(elapsed, 1),
        "alignment_total": total,
        "alignment_correct": correct,
        "alignment_accuracy": round(correct / total, 3) if total else None,
        "align_results": align_results,
    }


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------


def load_dataset() -> dict[str, Any]:
    if not DATASET_PATH.exists():
        raise EvalError(f"黄金集不存在: {DATASET_PATH}")
    return yaml.safe_load(DATASET_PATH.read_text(encoding="utf-8"))


def check_docs_ready(dataset: dict[str, Any], client: httpx.Client) -> tuple[int, int]:
    ready = not_ready = 0
    for doc in dataset["documents"].values():
        did = doc["expected_document_id"]
        try:
            r = client.get(f"/v1/documents/{did}", timeout=15)
            st = r.json().get("status")
        except Exception:
            st = "unreachable"
        if st == "ready":
            ready += 1
        else:
            not_ready += 1
            print(f"  ⚠️ {doc.get('brand_name', '?')} {did[:20]} status={st}")
    return ready, not_ready


def _record_f1(matched: int, pred_total: int, gold_total: int) -> float | None:
    if pred_total + gold_total == 0:
        return None
    return round(2 * matched / (pred_total + gold_total), 4)


def compute_summary(
    single_results: list[dict[str, Any]],
    multi_results: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    total_tp = sum(r.get("tp", 0) for r in single_results)
    total_fp = sum(r.get("fp", 0) for r in single_results)
    total_fn = sum(r.get("fn", 0) for r in single_results)
    total_strict = sum(r.get("strict_matches", 0) for r in single_results)
    total_relaxed = sum(r.get("relaxed_matches", 0) for r in single_results)
    total_gold_found = sum(r.get("gold_found_total", 0) for r in single_results)
    total_pred_found = sum(r.get("pred_found_total", 0) for r in single_results)
    total_neg = sum(r.get("neg_total", 0) for r in single_results)
    total_neg_fp = sum(r.get("neg_fp", 0) for r in single_results)

    presence_p = total_tp / (total_tp + total_fp) if (total_tp + total_fp) else None
    presence_r = total_tp / (total_tp + total_fn) if (total_tp + total_fn) else None
    presence_f1 = (
        2 * presence_p * presence_r / (presence_p + presence_r)
        if presence_p and presence_r
        else None
    )
    ihr = total_neg_fp / total_neg if total_neg else 0.0

    by_difficulty: dict[str, dict[str, Any]] = {}
    for diff in ("easy", "medium", "hard"):
        sub = [r for r in single_results if r.get("difficulty") == diff]
        if not sub:
            continue
        s_m = sum(r.get("strict_matches", 0) for r in sub)
        g_t = sum(r.get("gold_found_total", 0) for r in sub)
        p_t = sum(r.get("pred_found_total", 0) for r in sub)
        by_difficulty[diff] = {
            "cases": len(sub),
            "strict_matches": s_m,
            "gold_records": g_t,
            "strict_recall": round(s_m / g_t, 4) if g_t else None,
            "strict_record_f1": _record_f1(s_m, p_t, g_t),
        }

    m_list = multi_results or []
    align_total = sum(r.get("alignment_total", 0) or 0 for r in m_list)
    align_correct = sum(r.get("alignment_correct", 0) or 0 for r in m_list)
    align_acc = align_correct / align_total if align_total else None

    return {
        "presence_precision": round(presence_p, 4) if presence_p is not None else None,
        "presence_recall": round(presence_r, 4) if presence_r is not None else None,
        "presence_f1": round(presence_f1, 4) if presence_f1 is not None else None,
        "strict_matches_total": total_strict,
        "relaxed_matches_total": total_relaxed,
        "gold_found_total": total_gold_found,
        "pred_found_total": total_pred_found,
        "strict_record_recall": (
            round(total_strict / total_gold_found, 4) if total_gold_found else None
        ),
        "strict_record_f1": _record_f1(total_strict, total_pred_found, total_gold_found),
        "relaxed_record_f1": _record_f1(total_relaxed, total_pred_found, total_gold_found),
        "intrinsic_hallucination_rate": round(ihr, 4),
        "neg_total": total_neg,
        "neg_fp": total_neg_fp,
        "alignment_total": align_total,
        "alignment_correct": align_correct,
        "alignment_accuracy": round(align_acc, 4) if align_acc is not None else None,
        "by_difficulty": by_difficulty,
    }


def check_gates(summary: dict[str, Any]) -> list[dict[str, Any]]:
    gates: list[dict[str, Any]] = []
    ihr = summary.get("intrinsic_hallucination_rate")
    gates.append(
        {
            "门槛": "内在幻觉率 ≤ 1.0%",
            "实测": f"{ihr * 100:.1f}%" if ihr is not None else "-",
            "达标": ihr is not None and ihr <= 0.01,
        }
    )
    f1 = summary.get("presence_f1")
    gates.append(
        {
            "门槛": "Parameter Presence F1 ≥ 0.94",
            "实测": f"{f1:.4f}" if f1 is not None else "-",
            "达标": f1 is not None and f1 >= 0.94,
        }
    )
    aa = summary.get("alignment_accuracy")
    gates.append(
        {
            "门槛": "Alignment Status Accuracy ≥ 0.90",
            "实测": f"{aa:.4f}" if aa is not None else "-",
            "达标": aa is not None and aa >= 0.90,
        }
    )
    return gates


def main() -> None:
    parser = argparse.ArgumentParser(description="参数抽取评测评分器")
    parser.add_argument("--split", choices=("tuning", "test", "all"), default="all")
    parser.add_argument("--run-name", required=True, help="本次运行名（结果存 eval/ans/<名称>/）")
    parser.add_argument(
        "--force-refresh", action="store_true", help="冷抽模式：忽略缓存强制重抽"
    )
    parser.add_argument("--base-url", default=BASE_URL)
    args = parser.parse_args()

    dataset = load_dataset()
    ans_dir = ANS_ROOT / args.run_name
    ans_dir.mkdir(parents=True, exist_ok=True)

    doc_map = {alias: doc["expected_document_id"] for alias, doc in dataset["documents"].items()}

    with httpx.Client(base_url=args.base_url, timeout=1800) as client:
        print("=== 检查文档就绪状态 ===")
        ready, not_ready = check_docs_ready(dataset, client)
        print(f"就绪 {ready}/{ready + not_ready}")
        if not_ready:
            print("⚠️ 有文档未就绪，相关用例可能失败")

        single_cases = dataset["single_document_cases"]
        multi_cases = dataset["multi_document_cases"]
        if args.split != "all":
            single_cases = [c for c in single_cases if c.get("split") == args.split]
            multi_cases = [c for c in multi_cases if c.get("split") == args.split]

        print(f"\n=== 执行单文档抽取用例（{len(single_cases)} 个）===")
        single_results = []
        for i, case in enumerate(single_cases, 1):
            print(
                f"[{i}/{len(single_cases)}] {case['case_id']} ({case.get('difficulty')})...",
                flush=True,
            )
            try:
                r = eval_single_case(case, doc_map, client, force_refresh=args.force_refresh)
            except Exception as exc:
                print(f"  ❌ runner 异常: {exc}")
                r = {
                    "case_id": case["case_id"],
                    "status": "runner_error",
                    "error": str(exc),
                    "tp": 0,
                    "fn": 0,
                    "fp": 0,
                    "strict_matches": 0,
                    "relaxed_matches": 0,
                    "gold_found_total": 0,
                    "pred_found_total": 0,
                    "neg_total": 0,
                    "neg_fp": 0,
                    "elapsed": 0,
                    "param_results": [],
                    "poll_rounds": 0,
                    "split": case.get("split"),
                    "difficulty": case.get("difficulty"),
                    "scenario_tags": case.get("scenario_tags") or [],
                }
            single_results.append(r)
            pr = r.get("param_results") or []
            ok = all(p.get("pass_strict") for p in pr if "pass_strict" in p)
            print(
                f"  {'✅' if ok and r['status'] == 'completed' else '❌'} "
                f"{r['status']} elapsed={r['elapsed']}s tp={r.get('tp', 0)} "
                f"fn={r.get('fn', 0)} fp={r.get('fp', 0)} "
                f"strict={r.get('strict_matches', 0)}/{r.get('gold_found_total', 0)}"
            )

        print(f"\n=== 执行多手册对比用例（{len(multi_cases)} 个）===")
        multi_results = []
        for i, case in enumerate(multi_cases, 1):
            print(
                f"[{i}/{len(multi_cases)}] {case['case_id']} ({case.get('difficulty')})...",
                flush=True,
            )
            r = eval_multi_case(case, doc_map, client)
            multi_results.append(r)
            acc = r.get("alignment_accuracy")
            print(
                f"  {'✅' if r.get('status') != 'runner_error' else '❌'} "
                f"{r.get('status', '-')} accuracy={acc}"
            )

    summary = compute_summary(single_results, multi_results)
    gates = check_gates(summary)

    report = {
        "run_name": args.run_name,
        "split": args.split,
        "model": _current_model(),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "single_results": single_results,
        "multi_results": multi_results,
        "summary": summary,
        "gates": gates,
    }

    (ans_dir / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    _write_markdown(report, ans_dir / "report.md")

    print("\n=== 评测汇总 ===")
    print(f"Parameter Presence F1: {summary.get('presence_f1')}")
    print(
        f"Strict Matches: {summary.get('strict_matches_total')}/{summary.get('gold_found_total')} "
        f"(Record F1={summary.get('strict_record_f1')})"
    )
    print(f"内在幻觉率: {summary.get('intrinsic_hallucination_rate')}")
    print(
        f"对齐准确率: {summary.get('alignment_accuracy')} "
        f"({summary.get('alignment_correct')}/{summary.get('alignment_total')})"
    )
    print("\n门槛判定:")
    for g in gates:
        print(f"  {'✅' if g['达标'] else '❌'} {g['门槛']}: {g['实测']}")
    print(f"\n报告已写入 {ans_dir}/report.json 与 report.md")


def _current_model() -> str:
    env_path = Path(".env")
    if not env_path.exists():
        return "unknown"
    for line in env_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("DATASHEET_LLM_MODEL="):
            return line.split("=", 1)[1].strip()
    return "unknown"


def _write_markdown(report: dict[str, Any], path: Path) -> None:
    lines = [
        f"# 评测报告：{report['run_name']}",
        "",
        f"- 时间：{report['timestamp']}",
        f"- split：{report['split']}",
        f"- 模型：`{report['model']}`",
        "",
        "## 汇总指标",
        "",
        "| 指标 | 数值 |",
        "|---|---|",
    ]
    s = report["summary"]
    for k, v in s.items():
        if k == "by_difficulty":
            continue
        lines.append(f"| {k} | {v} |")
    if s.get("by_difficulty"):
        lines += [
            "",
            "## 分难度切片",
            "",
            "| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |",
            "|---|---|---|---|---|",
        ]
        for diff, stat in s["by_difficulty"].items():
            lines.append(
                f"| {diff} | {stat['cases']} | "
                f"{stat['strict_matches']}/{stat['gold_records']} | "
                f"{stat['strict_recall']} | {stat['strict_record_f1']} |"
            )
    lines += ["", "## 门槛判定", "", "| 门槛 | 实测 | 达标 |", "|---|---|---|"]
    for g in report.get("gates") or []:
        lines.append(f"| {g['门槛']} | {g['实测']} | {'✅' if g['达标'] else '❌'} |")
    lines += [
        "",
        "## 单文档用例明细",
        "",
        "| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in report.get("single_results") or []:
        lines.append(
            f"| {r['case_id']} | {r.get('difficulty', '-')} | {r.get('status', '-')} | "
            f"{r.get('elapsed', '-')} | {r.get('tp', 0)} | {r.get('fn', 0)} | "
            f"{r.get('fp', 0)} | {r.get('strict_matches', 0)}/{r.get('gold_found_total', 0)} |"
        )
    lines += [
        "",
        "## 多手册对比用例明细",
        "",
        "| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |",
        "|---|---|---|---|---|---|",
    ]
    for r in report.get("multi_results") or []:
        lines.append(
            f"| {r['case_id']} | {r.get('difficulty', '-')} | {r.get('elapsed', '-')} | "
            f"{r.get('alignment_total', '-')} | {r.get('alignment_correct', '-')} | "
            f"{r.get('alignment_accuracy', '-')} |"
        )
    path.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    try:
        main()
    except EvalError as exc:
        print(f"错误: {exc}", file=sys.stderr)
        sys.exit(1)
