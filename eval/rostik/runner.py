"""rostik70 数据集的参数抽取评测 runner。

评测对象：/home/10362862/workspace/data/dataset/rostik70-full/ 下 48 个含 PDF 的案例。
方式：将 gold_raw.json 的 Attribute+Measurement 图转成参数断言（custom_parameters），
逐 case 发起抽取，按值+单位匹配打分。

用法：
    uv run python eval/rostik/runner.py --cases 5            # 前 5 个案例
    uv run python eval/rostik/runner.py --run-name full      # 全量
"""

from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import time
from pathlib import Path

import httpx

DATASET_ROOT = Path('/home/10362862/workspace/data/dataset/rostik70-full')
EVAL_DIR = Path(__file__).resolve().parent
ANS_ROOT = EVAL_DIR / 'ans'
BASE_URL = 'http://127.0.0.1:8001'

NUM_RE = re.compile(r'^[+-]?\d+(?:\.\d+)?$')

# 单位换算到 SI 基准（与主评测 runner 同规则）
UNIT_CONV = {
    'V': 1.0, 'MV': 1e-3, 'mV': 1e-3,
    'A': 1.0, 'MA': 1e-3, 'mA': 1e-3, 'UA': 1e-6, 'uA': 1e-6, 'µA': 1e-6,
    'HZ': 1.0, 'HZ': 1.0, 'KHZ': 1e3, 'kHz': 1e3, 'MHZ': 1e6, 'MHz': 1e6, 'GHZ': 1e9, 'GHz': 1e9,
    'S': 1.0, 'MS': 1e-3, 'ms': 1e-3, 'US': 1e-6, 'us': 1e-6, 'NS': 1e-9, 'ns': 1e-9,
    'C': 1.0, '°C': 1.0, 'F': 1.0,
    'PF': 1e-12, 'pF': 1e-12, 'NF': 1e-9, 'nF': 1e-9, 'UF': 1e-6, 'uF': 1e-6,
    'OHM': 1.0, 'KOHM': 1e3, 'MOHM': 1e6,
    'MBIT': 1e6, 'MB': 1e6, 'GB': 1e9,
}


def _to_base(value: float, unit: str | None) -> float | None:
    if unit is None:
        return value
    u = unit.strip().replace('Ω', 'OHM').replace('µ', 'u')
    factor = UNIT_CONV.get(u) or UNIT_CONV.get(u.upper())
    if factor is None:
        return None
    return value * factor


def value_match(pred_val, pred_unit, gold_val, gold_unit) -> bool:
    """数值等价：pred 换算到基准后与 gold 相等（相对容差 1e-4）。"""
    if pred_val is None or gold_val is None:
        return False
    try:
        pv = float(str(pred_val).strip())
        gv = float(gold_val)
    except (ValueError, TypeError):
        # 非数值（枚举/文本）：字符串等价
        return str(pred_val).strip().upper() == str(gold_val).strip().upper()
    if gv == 0:
        return abs(pv) <= 1e-15
    bp = _to_base(pv, pred_unit)
    bg = _to_base(gv, gold_unit)
    if bp is None or bg is None:
        # 单位未知时直接比值
        bp, bg = pv, gv
    return abs(bp - bg) <= max(1e-4 * abs(bg), 1e-15)


def parse_gold(case_dir: Path) -> dict:
    """把 gold_raw.json 转成参数断言：{attr_id: {desc, measurements: [{value, unit, cond}]}}。"""
    d = json.load(open(case_dir / 'gold_raw.json'))
    nodes = {n['id']: n for n in d.get('nodes', [])}
    attrs = {}
    for n in d.get('nodes', []):
        if n.get('type') != 'Attribute':
            continue
        attrs[n['id']] = {
            'description': n.get('properties', {}).get('description', ''),
            'measurements': [],
        }
    for r in d.get('relationships', []):
        if r.get('type') != 'FOR_ATTRIBUTE':
            continue
        meas = nodes.get(r.get('source'))
        attr = attrs.get(r.get('target'))
        if meas and attr is not None:
            p = meas.get('properties', {})
            attr['measurements'].append({
                'value': p.get('value'),
                'unit': p.get('unit'),
                'conditions': p.get('test_conditions'),
            })
    return attrs


def _infer_dimension(attr_id: str, measurements: list[dict]) -> str:
    """按 id 关键词与黄金单位推断量纲枚举值。"""
    text = attr_id.lower()
    units = {str(m.get('unit') or '').strip().lower() for m in measurements}
    if any(u in ('v', 'mv', 'kv') for u in units) or 'voltage' in text:
        return 'voltage'
    if any(u in ('a', 'ma', 'ua', 'na') for u in units) or 'current' in text:
        return 'current'
    if any(u in ('ms', 'us', 'ns', 's') for u in units) and 'time' in text:
        return 'time'
    if any(u in ('mhz', 'khz', 'hz', 'ghz') for u in units) or 'frequency' in text:
        return 'frequency'
    if any(u in ('c', '°c') for u in units) or 'temperature' in text:
        return 'temperature'
    if any(u in ('pf', 'nf', 'uf') for u in units) or 'capacitance' in text:
        return 'capacitance'
    if any(u in ('ohm', 'kohm') for u in units) or 'resistance' in text:
        return 'resistance'
    if any(u in ('mw', 'w') for u in units) or 'power' in text:
        return 'power'
    if 'count' in text or 'pin' in text or 'density' in text or 'size' in text or 'organization' in text:
        return 'enum'
    return 'text'


def derive_custom_parameters(attrs: dict) -> list[dict]:
    """从 attribute id 推导 custom_parameters 定义。"""
    params = []
    for attr_id, info in attrs.items():
        params.append({
            'key': attr_id,
            'display_name': attr_id.replace('_', ' '),
            'symbols': [],
            'aliases': [],
            'dimension': _infer_dimension(attr_id, info['measurements']),
            'canonical_unit': None,
            'description': info['description'][:200],
            'allowed_domains': ['electrical_characteristics', 'recommended_operating',
                                'application_notes', 'other'],
        })
    return params


def norm_attr_id(attr_id: str) -> set[str]:
    """generate candidate keys the extractor might return for this attribute."""
    out = {attr_id}
    if attr_id.endswith(('_min', '_max', '_typ')):
        out.add(attr_id.rsplit('_', 1)[0])
        out.add(attr_id.replace('_', ''))
    out.add(attr_id.replace('_', ''))
    return {s.lower() for s in out}


def eval_case(case_dir: Path, client: httpx.Client, force: bool) -> dict:
    name = case_dir.name
    pdf = case_dir / 'datasheet.pdf'
    gold = parse_gold(case_dir)
    src_line = open(case_dir / 'source.txt').readline().strip().split('|')
    brand, mpn = (src_line[1], src_line[2]) if len(src_line) >= 3 else ('?', '?')

    result = {'case': name, 'brand': brand, 'mpn': mpn,
              'gold_attrs': len(gold),
              'gold_measurements': sum(len(v['measurements']) for v in gold.values()),
              'matched': 0, 'value_wrong': 0, 'missed': 0, 'elapsed': 0,
              'status': '-', 'detail': []}

    # ① 上传（幂等：同一 sha 的 document_id 固定）
    import hashlib
    sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
    doc_id = f'doc-{sha[:32]}'
    try:
        r = client.get(f'/v1/documents/{doc_id}', timeout=15)
        if r.status_code != 200 or r.json().get('status') != 'ready':
            files = {'file': (pdf.name, pdf.read_bytes(), 'application/pdf')}
            up = client.post('/v1/documents', files=files, timeout=120)
            if up.status_code not in (200, 201, 202):
                result['status'] = 'upload_failed'
                return result
    except Exception as exc:
        result['status'] = f'check_failed: {exc}'
        return result

    # ② 等待 ready
    for _ in range(60):
        st = client.get(f'/v1/documents/{doc_id}', timeout=15).json().get('status')
        if st == 'ready':
            break
        time.sleep(10)
    else:
        result['status'] = 'parse_timeout'
        return result

    # ③ 构造 custom_parameters 并发起抽取
    custom = derive_custom_parameters(gold)
    payload = {
        'document_ids': [doc_id],
        'custom_parameters': custom,
        'wait': True,
        'wait_timeout_seconds': 600,
    }
    if force:
        payload['force_refresh'] = True
    t0 = time.time()
    try:
        resp = client.post('/v1/parameter-extractions', json=payload, timeout=1500)
        body = resp.json()
    except Exception as exc:
        result['status'] = f'extraction_error: {str(exc)[:80]}'
        return result
    result['elapsed'] = round(time.time() - t0, 1)

    if body.get('status') == 'failed':
        result['status'] = f'extraction_failed: {str(body.get("error"))[:80]}'
        return result
    result['status'] = body.get('status')

    # ④ 收集系统输出：parameter_key → normalized 值列表
    pred_by_key: dict[str, list[dict]] = {}
    for r_ in body.get('results') or []:
        for f in r_.get('facts') or []:
            if f.get('status') != 'found':
                continue
            nv = f.get('normalized_values') or {}
            rv = f.get('raw_values') or {}
            pred_by_key.setdefault(f['parameter_key'].lower(), []).append({
                'min': nv.get('min') or rv.get('min'),
                'typ': nv.get('typ') or rv.get('typ'),
                'max': nv.get('max') or rv.get('max'),
                'nominal': nv.get('nominal') or rv.get('nominal'),
                'value': None,
                'unit': nv.get('unit') or rv.get('unit'),
                'domain': f.get('section_domain'),
            })
    # 单值情况（LLM 可能直接填 min=typ=max=value）：提取 value 字段
    for lst in pred_by_key.values():
        for item in lst:
            if item['value'] is None:
                cands = [item[s] for s in ('typ', 'nominal', 'min', 'max') if item[s] is not None]
                item['value'] = cands[0] if cands else None

    # ⑤ 打分：逐黄金 Measurement 匹配
    for attr_id, info in gold.items():
        cand_keys = norm_attr_id(attr_id)
        preds = []
        for ck in cand_keys:
            preds.extend(pred_by_key.get(ck, []))

        slot = 'min' if attr_id.endswith('_min') else ('max' if attr_id.endswith('_max') else ('typ' if attr_id.endswith('_typ') else None))

        best = None
        for p in preds:
            if slot:
                pv = p.get(slot)
            else:
                pv = p.get('value') or p.get('typ') or p.get('min') or p.get('max') or p.get('nominal')
            if pv is None:
                continue
            if value_match(pv, p.get('unit'),
                           info['measurements'][0]['value'] if info['measurements'] else None,
                           info['measurements'][0]['unit'] if info['measurements'] else None):
                best = p
                break
        entry = {'attr': attr_id, 'gold': info['measurements'][0] if info['measurements'] else None,
                 'matched': best is not None}
        if best is not None:
            result['matched'] += 1
            entry['pred'] = {k: best.get(k) for k in ('min', 'typ', 'max', 'unit', 'domain')}
        elif preds:
            result['value_wrong'] += 1
            entry['pred_count'] = len(preds)
        else:
            result['missed'] += 1
        result['detail'].append(entry)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description='rostik70 参数抽取评测')
    parser.add_argument('--cases', type=int, default=0, help='只跑前 N 个案例（0=全部）')
    parser.add_argument('--part', choices=('1', '2'), help='分两批跑（1=前半，2=后半）')
    parser.add_argument('--parse-only', action='store_true',
                        help='只上传解析到 ready，不发起抽取')
    parser.add_argument('--run-name', default='run')
    parser.add_argument('--force-refresh', action='store_true')
    parser.add_argument('--base-url', default=BASE_URL)
    args = parser.parse_args()

    ans_dir = ANS_ROOT / args.run_name
    ans_dir.mkdir(parents=True, exist_ok=True)

    cases = sorted(p for p in DATASET_ROOT.glob('case_*') if (p / 'datasheet.pdf').exists())
    if args.cases:
        cases = cases[:args.cases]
    if args.part:
        mid = (len(cases) + 1) // 2
        cases = cases[:mid] if args.part == '1' else cases[mid:]
    print(f"本批 {len(cases)} 个案例" + ("（仅解析）" if args.parse_only else ""))
    print(f"共 {len(cases)} 个案例")

    results = []
    with httpx.Client(base_url=args.base_url, timeout=1800) as client:
        if args.parse_only:
            import hashlib
            for i, case_dir in enumerate(cases, 1):
                pdf = case_dir / 'datasheet.pdf'
                sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
                doc_id = f'doc-{sha[:32]}'
                print(f"[{i}/{len(cases)}] {case_dir.name} -> {doc_id[:20]}...", flush=True)
                t0 = time.time()
                try:
                    r = client.get(f'/v1/documents/{doc_id}', timeout=15)
                    if r.status_code != 200:
                        up = client.post('/v1/documents',
                                         files={'file': (pdf.name, pdf.read_bytes(), 'application/pdf')},
                                         timeout=120)
                        if up.status_code not in (200, 201, 202):
                            print(f"  上传失败: {up.text[:80]}")
                            results.append({'case': case_dir.name, 'status': 'upload_failed'})
                            continue
                    st = None
                    for _ in range(90):
                        st = client.get(f'/v1/documents/{doc_id}', timeout=15).json().get('status')
                        if st == 'ready':
                            break
                        time.sleep(10)
                    elapsed = round(time.time() - t0, 1)
                    print(f"  → {st} ({elapsed}s)")
                    results.append({'case': case_dir.name, 'doc_id': doc_id,
                                    'status': st, 'elapsed': elapsed})
                except Exception as exc:
                    print(f"  异常: {exc}")
                    results.append({'case': case_dir.name, 'status': f'error: {exc}'})
        else:
          for i, case_dir in enumerate(cases, 1):
            print(f"[{i}/{len(cases)}] {case_dir.name} ...", flush=True)
            r = eval_case(case_dir, client, force=args.force_refresh)
            results.append(r)
            print(f"  {r['status']} | gold={r['gold_measurements']} matched={r['matched']} "
                  f"wrong={r['value_wrong']} missed={r['missed']} elapsed={r['elapsed']}s")

    (ans_dir / 'results.json').write_text(
        json.dumps(results, ensure_ascii=False, indent=1), encoding='utf-8')

    # 汇总
    parse_only = bool(results) and all('gold_measurements' not in r for r in results)
    total_gold = sum(r.get('gold_measurements', 0) for r in results)
    total_matched = sum(r.get('matched', 0) for r in results)
    total_wrong = sum(r.get('value_wrong', 0) for r in results)
    total_missed = sum(r.get('missed', 0) for r in results)
    ok = sum(1 for r in results if r['status'] == 'completed')
    if parse_only:
        ready = sum(1 for r in results if r.get('status') == 'ready')
        total_t = sum(r.get('elapsed', 0) or 0 for r in results)
        summary = {'cases': len(cases), 'ready': ready,
                   'total_parse_seconds': round(total_t, 1),
                   'avg_parse_seconds': round(total_t / ready, 1) if ready else None}
    else:
        summary = {
            'cases': len(cases), 'completed': ok,
            'gold_measurements': total_gold,
            'matched': total_matched,
            'value_wrong': total_wrong,
            'missed': total_missed,
            'match_rate': round(total_matched / total_gold, 4) if total_gold else None,
        }
    (ans_dir / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1),
                                          encoding='utf-8')
    print(f"\n=== 汇总 ===")
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    print(f"\n结果已写入 {ans_dir}/")


if __name__ == '__main__':
    main()
