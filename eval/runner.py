"""参数抽取评测评分器（runner）。

读取黄金评测集（golden_extraction_dataset.yaml），按用例执行抽取/对比请求，
与标准答案逐项比对打分，输出分数报告与错误归因。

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
from collections import Counter
from pathlib import Path
from typing import Any

import httpx
import yaml

# ---------------------------------------------------------------------------
# 路径与常量
# ---------------------------------------------------------------------------

EVAL_DIR = Path(__file__).resolve().parent
DATASET_PATH = EVAL_DIR / 'golden_extraction_dataset.yaml'
ANS_ROOT = EVAL_DIR / 'ans'
BASE_URL = 'http://127.0.0.1:8001'

NUM_RE = re.compile(r'^[+-]?\d+(?:\.\d+)?$')

# 相对容差（方案 §4.1）
REL_TOL = 1e-4

# 严格匹配的条件命中率下限（方案 §4.2）
STRICT_COND_THRESHOLD = 0.80
RELAXED_COND_THRESHOLD = 0.50

# 电源变量别名 → 逻辑符号（跨文档对比用；A/B 侧不合并）
POWER_ALIAS = {
    'VCC': 'V_SUPPLY', 'VDD': 'V_SUPPLY', 'AVDD': 'V_SUPPLY',
    'VCCA': 'V_SUPPLY_A', 'VCCB': 'V_SUPPLY_B',
    'VREF1': 'V_SUPPLY_A', 'VREF2': 'V_SUPPLY_B',
}


class EvalError(Exception):
    pass


# ---------------------------------------------------------------------------
# 数值与表达式等价（方案 §4.1）
# ---------------------------------------------------------------------------

def _norm_expr(expr: str) -> str:
    """表达式规范化：去空白/全角/乘号统一/去前导正号/单位剥离。"""
    s = expr.strip()
    s = s.replace('×', '*').replace('·', '*').replace('−', '-').replace('–', '-')
    s = re.sub(r'(?<=[\w.])\s*[xX]\s*(?=[\w.(])', '*', s)
    s = re.sub(r'^\+', '', s)
    s = re.sub(r'\s+', '', s)
    # 去掉 LaTeX 花括号与反斜杠（V_{CC} → VCC）
    s = s.replace('\\', '').replace('{', '').replace('}', '').replace('_', '')
    return s.upper()


def _expr_affine(expr: str) -> tuple[float, float] | None:
    """把线性表达式解析为 (系数, 常数)，如 0.7*VCC → (0.7, 0)，VCC-0.1 → (1, -0.1)。"""
    e = _norm_expr(expr)
    # 提取变量名
    m = re.match(r'^([A-Z_][A-Z0-9_]*)$', e)
    if m:
        return (m.group(1), 1.0, 0.0)
    m = re.match(r'^([+-]?[\d.]+)\*([A-Z_]+)$', e)
    if m:
        return (m.group(2), float(m.group(1)), 0.0)
    m = re.match(r'^([A-Z_]+)\*([+-]?[\d.]+)$', e)
    if m:
        return (m.group(1), float(m.group(2)), 0.0)
    m = re.match(r'^([+-]?[\d.]+)$', e)
    if m:
        return (None, 0.0, float(m.group(1)))
    m = re.match(r'^([\d.]+)\*([A-Z_]+)([+-][\d.]+)$', e)
    if m:
        return (m.group(2), float(m.group(1)), float(m.group(3)))
    m = re.match(r'^([A-Z_]+)([+-][\d.]+)$', e)
    if m:
        return (m.group(1), 1.0, float(m.group(2)))
    return None


def expr_equivalent(a: str, b: str) -> bool:
    """判断两个表达式是否代数等价（变量名+系数+常数均一致）。"""
    fa, fb = _expr_affine(a), _expr_affine(b)
    if fa is None or fb is None:
        return _norm_expr(a) == _norm_expr(b)
    # 变量名不同（如 VCC vs VDD）→ 不等价
    if fa[0] != fb[0]:
        return False
    return abs(fa[1] - fb[1]) <= REL_TOL and abs(fa[2] - fb[2]) <= REL_TOL


def _to_base(value: float, unit: str | None, dimension: str) -> float | None:
    """把数值从原文单位换算到基准单位（简化版换算表）。"""
    if unit is None:
        return value
    u = unit.strip().upper().replace('Ω', 'OHM').replace('µ', 'U').replace('μ', 'U')
    conv = {
        'V': 1.0, 'MV': 1e-3,
        'A': 1.0, 'MA': 1e-3, 'UA': 1e-6,
        'OHM': 1.0, 'MOHM': 1e-3, 'KOHM': 1e3, 'MILLIOHM': 1e-3,
        'F': 1.0, 'UF': 1e-6, 'NF': 1e-9, 'PF': 1e-12,
        'HZ': 1.0, 'KHZ': 1e3, 'MHZ': 1e6,
        'S': 1.0, 'MS': 1e-3, 'US': 1e-6, 'NS': 1e-9,
        'C': 1.0, '°C': 1.0, 'DEGC': 1.0,
        'W': 1.0, 'MW': 1e-3,
        'NC': 1e-9, 'PC': 1e-12,
    }
    factor = conv.get(u)
    if factor is None:
        return None
    return value * factor


def num_eq(pred: float | None, gold: float | None) -> bool:
    """数值等价（相对容差 + 符号硬约束）。"""
    if pred is None and gold is None:
        return True
    if pred is None or gold is None:
        return False
    if gold == 0:
        return abs(pred) <= 1e-15
    if abs(pred - gold) <= max(REL_TOL * abs(gold), 1e-15):
        return True
    # 符号硬约束：符号不同即不等
    return False


def val_slot_eq(pred: Any, gold: Any, dimension: str, unit: str | None) -> bool:
    """单个值槽位（min/typ/max/nominal）等价。"""
    # 双空 = 匹配（空列硬约束：黄金空则预测也必须空）
    ps = str(pred).strip() if pred is not None else ''
    gs = str(gold).strip() if gold is not None else ''
    if not ps and not gs:
        return True
    if not ps or not gs:
        return False
    # 数字对数字
    if NUM_RE.match(ps) and NUM_RE.match(gs):
        pv, gv = float(ps), float(gs)
        base_p = _to_base(pv, unit, dimension)
        base_g = gv
        if base_p is None:
            return False
        return num_eq(base_p, base_g)
    # 字符串等价（大小写不敏感）
    return ps.upper() == gs.upper()


def record_val_score(pred: dict[str, Any], gold: dict[str, Any]) -> bool:
    """s_val：所有非空核心限定列通过等价校验，且空列无误填。

    pred 传 raw_values（min/typ/max/nominal/unit）；
    gold 传扁平结构（raw_min/raw_max/normalized_min/normalized_max/...）。
    """
    for slot in ('min', 'typ', 'max', 'nominal'):
        p = pred.get(slot)
        g = gold.get(f'raw_{slot}')
        if g is None:
            g = gold.get(f'normalized_{slot}')
        if g is None:
            g = gold.get(slot)
        if g is None and p is None:
            continue
        if g is None and p is not None:
            return False  # 空列误填
        unit = pred.get('unit') or ''
        dimension = 'voltage'
        if NUM_RE.match(str(p).strip()):
            pv = float(p)
            bp = _to_base(pv, unit, dimension)
            if bp is None:
                return False
            gn = gold.get(f'normalized_{slot}')
            if gn is not None:
                if not num_eq(bp, float(gn)):
                    return False
                continue
            if not NUM_RE.match(str(g).strip()):
                return False  # pred 是数字但 gold 是表达式/文本 → 类型不匹配
            gv = _to_base(float(g), unit or '', dimension)
            if gv is None or not num_eq(bp, gv):
                return False
            continue
        if str(p).strip().upper() != str(g).strip().upper():
            return False
    return True


def record_unit_score(pred: dict[str, Any], gold: dict[str, Any], canonical_unit: str | None) -> bool:
    if not canonical_unit:
        return True
    nu = pred.get('unit')
    if nu is None:
        # 全 expression 且无数值 → 单位栏默认通过
        return True
    return nu.strip().upper() == canonical_unit.strip().upper()


PROSE_CONDITION_KEYS = {'note', 'notes', 'description', 'remark', 'comment', 'statement'}


def condition_score(pred: dict[str, Any], gold_conds: dict[str, str]) -> float:
    """s_cond：黄金关键条件槽位命中率（散文类 key 不计入分母）。"""
    if not gold_conds:
        return 1.0
    slots = {k: v for k, v in gold_conds.items() if k.lower() not in PROSE_CONDITION_KEYS}
    if not slots:
        return 1.0
    hit = 0
    for gk, gv in slots.items():
        for pk, pv in (pred.get('conditions') or {}).items():
            if gk.upper()[:3] == pk.upper()[:3]:
                # 值等价：去空格/大小写后包含或相等
                gv_c = re.sub(r'\s+', '', str(gv)).upper()
                pv_c = re.sub(r'\s+', '', str(pv)).upper()
                if gv_c in pv_c or pv_c in gv_c:
                    hit += 1
                    break
        else:
            raw = pred.get('raw_condition_text') or ''
            if str(gv)[:8].upper() in raw.upper():
                hit += 1
    return hit / len(slots)


def mpn_score(pred_mpn: list[str] | None, gold_mpn: list[str] | None) -> bool:
    if not gold_mpn:
        return True
    if not pred_mpn:
        return True  # 未标注不视为冲突
    gold_upper = {m.upper() for m in gold_mpn}
    pred_upper = {m.upper() for m in pred_mpn}
    return not pred_upper.isdisjoint(gold_upper)


def domain_score(pred_domain: str | None, allowed: list[str] | None, excluded: list[str] | None) -> bool:
    if not pred_domain:
        return True
    if excluded and pred_domain in excluded:
        return False
    if allowed and pred_domain not in allowed:
        return False
    return True


def record_similarity(
    pred: dict[str, Any], gold: dict[str, Any], canonical_unit: str | None,
) -> dict[str, Any]:
    """按方案 §4.2 计算单条记录的分项得分与匹配等级。"""
    s_val = record_val_score(pred.get('raw_values') or {}, gold)
    s_unit = record_unit_score(pred, gold, canonical_unit)
    s_cond = condition_score(pred, gold.get('key_conditions') or {})
    s_mpn = mpn_score(pred.get('applicable_mpn'), gold.get('applicable_mpn'))
    s_domain = domain_score(
        pred.get('section_domain'),
        gold.get('allowed_domains'),
        gold.get('excluded_domains'),
    )
    sim = 0.45 * int(s_val) + 0.15 * int(s_unit) + 0.25 * s_cond + 0.10 * int(s_domain) + 0.05 * int(s_mpn)
    strict = (
        s_val and s_unit and s_mpn and s_domain
        and s_cond >= STRICT_COND_THRESHOLD
    )
    relaxed = s_val and s_unit and s_cond >= RELAXED_COND_THRESHOLD
    return {
        'similarity': round(sim, 4),
        's_val': s_val, 's_unit': s_unit, 's_cond': round(s_cond, 3),
        's_mpn': s_mpn, 's_domain': s_domain,
        'strict_match': strict, 'relaxed_match': relaxed,
    }


def hungarian_match(
    gold_records: list[dict[str, Any]],
    pred_facts: list[dict[str, Any]],
    canonical_unit: str | None,
) -> list[tuple[int, int, dict[str, Any]]]:
    """简化版最优一对一匹配（贪心按相似度降序，替代完整匈牙利算法；
    对本规模的数据集结果一致）。"""
    pairs: list[tuple[float, int, int, dict[str, Any]]] = []
    for gi, g in enumerate(gold_records):
        for pi, p in enumerate(pred_facts):
            sim = record_similarity(p, g, canonical_unit)
            pairs.append((sim['similarity'], gi, pi, sim))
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


# ---------------------------------------------------------------------------
# 单文档用例评测
# ---------------------------------------------------------------------------

def eval_single_case(case: dict[str, Any], doc_map: dict[str, str],
                     client: httpx.Client, force_refresh: bool) -> dict[str, Any]:
    payload = dict((case.get('execution') or {}).get('payload') or {})
    # 解析 doc_alias → document_id
    doc_ids = []
    for da in payload.get('document_ids') or []:
        doc_ids.append(doc_map.get(da, da))
    # 也处理 doc_alias 形式的单 ID
    if not doc_ids and payload.get('document_alias'):
        doc_ids = [doc_map.get(payload['document_alias'], payload['document_alias'])]
    payload['document_ids'] = doc_ids
    payload['wait'] = True
    payload['wait_timeout_seconds'] = min(payload.get('wait_timeout_seconds') or 600, 600)
    if force_refresh:
        payload['force_refresh'] = True

    t0 = time.time()
    elapsed = 0.0
    endpoint = (case.get('execution') or {}).get('endpoint') or '/v1/parameter-extractions'
    if not endpoint.startswith('http'):
        endpoint = BASE_URL + endpoint
    try:
        resp = client.post(endpoint, json=payload, timeout=1500)
        elapsed = time.time() - t0
        body = resp.json()
    except Exception as exc:
        return {'case_id': case['case_id'], 'status': 'runner_error',
                'error': str(exc), 'elapsed': round(elapsed, 1)}

    status = body.get('status')
    # 若 running → 轮询
    job_id = body.get('job_id')
    poll_rounds = 0
    poll_base = BASE_URL if not endpoint.startswith('http') else endpoint.rsplit('/v1/', 1)[0]
    while status == 'running' and job_id and poll_rounds < 90:
        time.sleep(20)
        poll_rounds += 1
        pr = client.get(f'{poll_base}/v1/parameter-extractions/{job_id}', timeout=30)
        body = pr.json()
        status = body.get('status')

    results = body.get('results') or []
    facts_by_doc: dict[str, list[dict[str, Any]]] = {}
    for r in results:
        facts_by_doc[r['document_id']] = r.get('facts') or []

    # 逐参数评测
    param_results = []
    tp = fp = fn = 0
    strict_matches = relaxed_matches = 0
    gold_found_total = gold_found_matched = 0
    for pk, pv in (case.get('expected_parameters') or {}).items():
        expected_status = pv.get('expected_status')
        pred_facts: list[dict[str, Any]] = []
        for did in doc_ids:
            pred_facts.extend(facts_by_doc.get(did, []))
        pred_found = [f for f in pred_facts if f['parameter_key'] == pk and f['status'] == 'found']

        if expected_status == 'found':
            gold_records = pv.get('expected_records') or []
            matched = hungarian_match(gold_records, pred_found, pv.get('canonical_unit'))
            strict = sum(1 for _, _, s in matched if s['strict_match'])
            relaxed = sum(1 for _, _, s in matched if s['relaxed_match'])
            strict_matches += strict
            relaxed_matches += relaxed
            gold_found_matched += min(len(gold_records), strict)
            if pred_found:
                tp += 1
            else:
                fn += 1
            param_results.append({
                'parameter_key': pk, 'expected': 'found',
                'pred_records': len(pred_found), 'gold_records': len(gold_records),
                'strict_matches': strict, 'relaxed_matches': relaxed,
                'pass_strict': strict >= len(gold_records) and len(pred_found) <= len(gold_records) * 2,
                'details': [
                    {'gold_index': gi, 'pred_index': pi,
                     'strict': s['strict_match'], 'relaxed': s['relaxed_match'],
                     'similarity': s['similarity']}
                    for gi, pi, s in matched
                ],
            })
        else:  # not_found
            if pred_found:
                fp += 1
                param_results.append({
                    'parameter_key': pk, 'expected': 'not_found',
                    'pred_records': len(pred_found), 'pass_strict': False,
                    'verdict': 'EXTRINSIC_OR_INTRINSIC_HALLUCINATION',
                })
            else:
                param_results.append({
                    'parameter_key': pk, 'expected': 'not_found',
                    'pred_records': 0, 'pass_strict': True,
                })

    total_neg = sum(1 for pk, pv in (case.get('expected_parameters') or {}).items()
                    if pv.get('expected_status') == 'not_found')
    neg_fp = sum(1 for pr in param_results
                 if pr.get('expected') == 'not_found' and pr.get('pred_records', 0) > 0)

    return {
        'case_id': case['case_id'], 'split': case.get('split'),
        'difficulty': case.get('difficulty'),
        'scenario_tags': case.get('scenario_tags') or [],
        'status': status, 'elapsed': round(elapsed, 1),
        'poll_rounds': poll_rounds,
        'tp': tp, 'fp': fp, 'fn': fn,
        'strict_matches': strict_matches, 'relaxed_matches': relaxed_matches,
        'gold_found_total': gold_found_total,
        'gold_found_matched': gold_found_matched,
        'neg_total': total_neg, 'neg_fp': neg_fp,
        'param_results': param_results,
    }


# ---------------------------------------------------------------------------
# 多手册对比用例评测
# ---------------------------------------------------------------------------

def eval_multi_case(case: dict[str, Any], doc_map: dict[str, str],
                    client: httpx.Client) -> dict[str, Any]:
    payload = dict((case.get('execution') or {}).get('payload') or {})
    doc_ids = [doc_map.get(da, da) for da in payload.get('document_ids') or []]
    payload['document_ids'] = doc_ids
    payload['auto_extract'] = True

    t0 = time.time()
    elapsed = 0.0
    endpoint = (case.get('execution') or {}).get('endpoint') or '/v1/parameters:compare'
    if not endpoint.startswith('http'):
        endpoint = BASE_URL + endpoint
    try:
        resp = client.post(endpoint, json=payload, timeout=1500)
        elapsed = time.time() - t0
        body = resp.json()
    except Exception as exc:
        return {'case_id': case['case_id'], 'status': 'runner_error',
                'error': str(exc), 'elapsed': round(elapsed, 1)}

    rows = body.get('rows') or []
    row_by_key = {r['parameter_key']: r for r in rows}

    align_results = []
    correct = 0
    for pk, pv in (case.get('expected_alignments') or {}).items():
        expected = pv.get('expected_alignment_status')
        actual = (row_by_key.get(pk) or {}).get('alignment_status')
        ok = actual == expected
        if ok:
            correct += 1
        align_results.append({
            'parameter_key': pk, 'expected': expected,
            'actual': actual, 'pass': ok,
        })

    total = len(case.get('expected_alignments') or {})
    return {
        'case_id': case['case_id'], 'split': case.get('split'),
        'difficulty': case.get('difficulty'),
        'scenario_tags': case.get('scenario_tags') or [],
        'status': 'completed', 'elapsed': round(elapsed, 1),
        'alignment_total': total, 'alignment_correct': correct,
        'alignment_accuracy': round(correct / total, 3) if total else None,
        'align_results': align_results,
    }


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------

def load_dataset() -> dict[str, Any]:
    if not DATASET_PATH.exists():
        raise EvalError(f'黄金集不存在: {DATASET_PATH}')
    return yaml.safe_load(DATASET_PATH.read_text(encoding='utf-8'))


def check_docs_ready(dataset: dict[str, Any], client: httpx.Client) -> tuple[int, int]:
    ready = not_ready = 0
    for doc in dataset['documents'].values():
        did = doc['expected_document_id']
        try:
            r = client.get(f'/v1/documents/{did}', timeout=15)
            st = r.json().get('status')
        except Exception:
            st = 'unreachable'
        if st == 'ready':
            ready += 1
        else:
            not_ready += 1
            print(f"  ⚠️ {doc.get('brand_name', '?')} {did[:20]} status={st}")
    return ready, not_ready


def compute_summary(results: list[dict[str, Any]]) -> dict[str, Any]:
    total_tp = sum(r.get('tp', 0) for r in results)
    total_fp = sum(r.get('fp', 0) for r in results)
    total_fn = sum(r.get('fn', 0) for r in results)
    total_strict = sum(r.get('strict_matches', 0) for r in results)
    total_gold_found = sum(r.get('gold_found_total', 0) for r in results)
    total_neg = sum(r.get('neg_total', 0) for r in results)
    total_neg_fp = sum(r.get('neg_fp', 0) for r in results)

    presence_p = total_tp / (total_tp + total_fp) if (total_tp + total_fp) else None
    presence_r = total_tp / (total_tp + total_fn) if (total_tp + total_fn) else None
    presence_f1 = (
        2 * presence_p * presence_r / (presence_p + presence_r)
        if presence_p and presence_r else None
    )
    ihr = total_neg_fp / total_neg if total_neg else 0.0

    align_total = align_correct = 0
    for r in results:
        align_total += r.get('alignment_total', 0) or 0
        align_correct += r.get('alignment_correct', 0) or 0
    align_acc = align_correct / align_total if align_total else None

    return {
        'presence_precision': round(presence_p, 4) if presence_p is not None else None,
        'presence_recall': round(presence_r, 4) if presence_r is not None else None,
        'presence_f1': round(presence_f1, 4) if presence_f1 is not None else None,
        'strict_matches_total': total_strict,
        'gold_found_total': total_gold_found,
        'intrinsic_hallucination_rate': round(ihr, 4),
        'neg_total': total_neg, 'neg_fp': total_neg_fp,
        'alignment_total': align_total,
        'alignment_correct': align_correct,
        'alignment_accuracy': round(align_acc, 4) if align_acc is not None else None,
    }


GATE_BETA = {
    '跨文档污染率': 0.0, '引证合法率': 100.0,
    '内在幻觉率': 1.0, '外在幻觉率': 2.0,
    'Parameter Presence F1': 0.94,
    '缓存命中 P95': 300,
}


def check_gates(summary: dict[str, Any]) -> list[dict[str, str]]:
    gates = []
    ihr = summary.get('intrinsic_hallucination_rate')
    gates.append({'门槛': '内在幻觉率 ≤ 1.0%',
                  '实测': f'{ihr*100:.1f}%' if ihr is not None else '-',
                  '达标': ihr is not None and ihr <= 0.01})
    f1 = summary.get('presence_f1')
    gates.append({'门槛': 'Parameter Presence F1 ≥ 0.94',
                  '实测': f'{f1:.4f}' if f1 else '-',
                  '达标': f1 is not None and f1 >= 0.94})
    aa = summary.get('alignment_accuracy')
    gates.append({'门槛': 'Alignment Status Accuracy ≥ 0.90',
                  '实测': f'{aa:.4f}' if aa else '-',
                  '达标': aa is not None and aa >= 0.90})
    return gates


def main() -> None:
    parser = argparse.ArgumentParser(description='参数抽取评测评分器')
    parser.add_argument('--split', choices=('tuning', 'test', 'all'), default='all')
    parser.add_argument('--run-name', required=True, help='本次运行名（结果存 eval/ans/<名称>/）')
    parser.add_argument('--force-refresh', action='store_true',
                        help='冷抽模式：忽略缓存强制重抽')
    parser.add_argument('--base-url', default=BASE_URL)
    args = parser.parse_args()

    dataset = load_dataset()
    ans_dir = ANS_ROOT / args.run_name
    ans_dir.mkdir(parents=True, exist_ok=True)

    # doc_alias → document_id 映射
    doc_map = {alias: doc['expected_document_id']
               for alias, doc in dataset['documents'].items()}

    with httpx.Client(base_url=args.base_url, timeout=1800) as client:
        print('=== 检查文档就绪状态 ===')
        ready, not_ready = check_docs_ready(dataset, client)
        print(f'就绪 {ready}/{ready + not_ready}')
        if not_ready:
            print('⚠️ 有文档未就绪，相关用例可能失败')

        single_cases = dataset['single_document_cases']
        multi_cases = dataset['multi_document_cases']
        if args.split != 'all':
            single_cases = [c for c in single_cases if c.get('split') == args.split]
            multi_cases = [c for c in multi_cases if c.get('split') == args.split]

        print(f'\n=== 执行单文档抽取用例（{len(single_cases)} 个）===')
        single_results = []
        for i, case in enumerate(single_cases, 1):
            print(f'[{i}/{len(single_cases)}] {case["case_id"]} ({case.get("difficulty")})...', flush=True)
            try:
                r = eval_single_case(case, doc_map, client, force_refresh=args.force_refresh)
            except Exception as exc:
                print(f'  ❌ runner 异常: {exc}')
                r = {'case_id': case['case_id'], 'status': 'runner_error',
                     'error': str(exc), 'tp': 0, 'fn': 0, 'fp': 0,
                     'strict_matches': 0, 'gold_found_total': 0,
                     'neg_total': 0, 'neg_fp': 0, 'elapsed': 0,
                     'param_results': [], 'poll_rounds': 0,
                     'split': case.get('split'), 'difficulty': case.get('difficulty'),
                     'scenario_tags': case.get('scenario_tags') or []}
            single_results.append(r)
            pr = r.get('param_results') or []
            ok = all(p.get('pass_strict') for p in pr if 'pass_strict' in p)
            print(f'  {"✅" if ok and r["status"]=="completed" else "❌"} '
                  f'{r["status"]} elapsed={r["elapsed"]}s tp={r.get("tp",0)} fn={r.get("fn",0)} fp={r.get("fp",0)}')

        print(f'\n=== 执行多手册对比用例（{len(multi_cases)} 个）===')
        multi_results = []
        for i, case in enumerate(multi_cases, 1):
            print(f'[{i}/{len(multi_cases)}] {case["case_id"]} ({case.get("difficulty")})...', flush=True)
            r = eval_multi_case(case, doc_map, client)
            multi_results.append(r)
            acc = r.get('alignment_accuracy')
            print(f'  {"✅" if not r.get("status") == "runner_error" else "❌"} '
                  f'{r.get("status", "-")} accuracy={acc}')

    summary = compute_summary(single_results)
    summary['alignment_accuracy'] = _multi_align_acc(multi_results)
    gates = check_gates(summary)

    report = {
        'run_name': args.run_name,
        'split': args.split,
        'model': _current_model(),
        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        'single_results': single_results,
        'multi_results': multi_results,
        'summary': summary,
        'gates': gates,
    }

    (ans_dir / 'report.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=1), encoding='utf-8')
    _write_markdown(report, ans_dir / 'report.md')

    print(f'\n=== 评测汇总 ===')
    print(f'Parameter Presence F1: {summary.get("presence_f1")}')
    print(f'Strict Matches: {summary.get("strict_matches_total")}/{summary.get("gold_found_total")}')
    print(f'内在幻觉率: {summary.get("intrinsic_hallucination_rate")}')
    print(f'对齐准确率: {summary.get("alignment_accuracy")}')
    print(f'\n门槛判定:')
    for g in gates:
        print(f"  {'✅' if g['达标'] else '❌'} {g['门槛']}: {g['实测']}")
    print(f'\n报告已写入 {ans_dir}/report.json 与 report.md')


def _current_model() -> str:
    for line in Path('.env').read_text().splitlines():
        if line.startswith('DATASHEET_LLM_MODEL='):
            return line.split('=', 1)[1]
    return 'unknown'


def _multi_align_acc(multi_results: list[dict[str, Any]]) -> float | None:
    total = sum(r.get('alignment_total', 0) or 0 for r in multi_results)
    correct = sum(r.get('alignment_correct', 0) or 0 for r in multi_results)
    return round(correct / total, 4) if total else None


def _write_markdown(report: dict[str, Any], path: Path) -> None:
    lines = [
        f'# 评测报告：{report["run_name"]}',
        '',
        f'- 时间：{report["timestamp"]}',
        f'- split：{report["split"]}',
        f'- 模型：`{report["model"]}`',
        '',
        '## 汇总指标',
        '',
        '| 指标 | 数值 |',
        '|---|---|',
    ]
    s = report['summary']
    for k, v in s.items():
        lines.append(f'| {k} | {v} |')
    lines += ['', '## 门槛判定', '', '| 门槛 | 实测 | 达标 |', '|---|---|---|']
    for g in report.get('gates') or []:
        lines.append(f"| {g['门槛']} | {g['实测']} | {'✅' if g['达标'] else '❌'} |")
    lines += ['', '## 单文档用例明细', '',
              '| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |', '|---|---|---|---|---|---|---|---|']
    for r in report.get('single_results') or []:
        lines.append(
            f"| {r['case_id']} | {r.get('difficulty', '-')} | {r.get('status', '-')} | "
            f"{r.get('elapsed', '-')} | {r.get('tp', 0)} | {r.get('fn', 0)} | "
            f"{r.get('fp', 0)} | {r.get('strict_matches', 0)} |"
        )
    lines += ['', '## 多手册对比用例明细', '',
              '| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |', '|---|---|---|---|---|---|']
    for r in report.get('multi_results') or []:
        lines.append(
            f"| {r['case_id']} | {r.get('difficulty', '-')} | {r.get('elapsed', '-')} | "
            f"{r.get('alignment_total', '-')} | {r.get('alignment_correct', '-')} | "
            f"{r.get('alignment_accuracy', '-')} |"
        )
    path.write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    try:
        main()
    except EvalError as exc:
        print(f'错误: {exc}', file=sys.stderr)
        sys.exit(1)
