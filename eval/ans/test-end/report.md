# 评测报告：test-end

- 时间：2026-12-09 01:42:48
- split：test
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.9483 |
| presence_f1 | 0.9735 |
| strict_matches_total | 53 |
| relaxed_matches_total | 68 |
| gold_found_total | 89 |
| pred_found_total | 103 |
| strict_record_recall | 0.5955 |
| strict_record_f1 | 0.5521 |
| relaxed_record_f1 | 0.7083 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 6 |
| neg_fp | 0 |
| alignment_total | 17 |
| alignment_correct | 12 |
| alignment_accuracy | 0.7059 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| medium | 11 | 25/48 | 0.5208 | 0.5102 |
| hard | 11 | 28/41 | 0.6829 | 0.5957 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.9735 | ✅ |
| Alignment Status Accuracy ≥ 0.90 | 0.7059 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S15 | hard | completed | 180.1 | 2 | 0 | 0 | 2/2 |
| EXT-S16 | medium | completed | 120.5 | 3 | 0 | 0 | 2/3 |
| EXT-S17 | hard | completed | 66.3 | 0 | 0 | 0 | 0/0 |
| EXT-S18 | medium | completed | 171.6 | 6 | 0 | 0 | 7/7 |
| EXT-S19 | medium | completed | 64.3 | 6 | 0 | 0 | 6/6 |
| EXT-S20 | hard | completed | 31.5 | 0 | 0 | 0 | 0/0 |
| EXT-S21 | hard | completed | 61.6 | 2 | 0 | 0 | 1/5 |
| EXT-S22 | hard | completed | 117.4 | 2 | 0 | 0 | 5/5 |
| EXT-S23 | hard | completed | 142.7 | 2 | 0 | 0 | 5/5 |
| EXT-S24 | hard | completed | 107.2 | 2 | 0 | 0 | 5/5 |
| EXT-S25 | hard | completed | 173.7 | 2 | 0 | 0 | 5/5 |
| EXT-S26 | medium | completed | 209.0 | 2 | 0 | 0 | 4/4 |
| EXT-S27 | medium | completed | 39.4 | 2 | 0 | 0 | 0/4 |
| EXT-S28 | medium | completed | 258.2 | 7 | 0 | 0 | 2/11 |
| EXT-S29 | hard | completed | 165.0 | 7 | 0 | 0 | 5/11 |
| EXT-S30 | medium | completed | 131.5 | 4 | 3 | 0 | 4/8 |
| EXT-S31 | medium | completed | 23.8 | 1 | 0 | 0 | 0/2 |
| EXT-S32 | medium | completed | 89.3 | 1 | 0 | 0 | 0/1 |
| EXT-S33 | hard | completed | 38.4 | 1 | 0 | 0 | 0/1 |
| EXT-S34 | hard | completed | 78.7 | 1 | 0 | 0 | 0/2 |
| EXT-S35 | medium | completed | 19.8 | 1 | 0 | 0 | 0/1 |
| EXT-S36 | medium | completed | 40.5 | 1 | 0 | 0 | 0/1 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M05 | easy | 0.0 | 1 | 1 | 1.0 |
| CMP-M06 | medium | 0.0 | 7 | 7 | 1.0 |
| CMP-M07 | hard | 0.0 | 2 | 0 | 0.0 |
| CMP-M08 | hard | 0.0 | 4 | 1 | 0.25 |
| CMP-M09 | hard | 0.0 | 1 | 1 | 1.0 |
| CMP-M11 | hard | 0.0 | 2 | 2 | 1.0 |