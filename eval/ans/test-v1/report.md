# 评测报告：test-v1

- 时间：2026-12-06 20:15:32
- split：test
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.8448 |
| presence_f1 | 0.9159 |
| strict_matches_total | 45 |
| relaxed_matches_total | 59 |
| gold_found_total | 89 |
| pred_found_total | 179 |
| strict_record_recall | 0.5056 |
| strict_record_f1 | 0.3358 |
| relaxed_record_f1 | 0.4403 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 6 |
| neg_fp | 0 |
| alignment_total | 17 |
| alignment_correct | 12 |
| alignment_accuracy | 0.7059 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| medium | 11 | 26/48 | 0.5417 | 0.3152 |
| hard | 11 | 19/41 | 0.4634 | 0.3689 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.9159 | ❌ |
| Alignment Status Accuracy ≥ 0.90 | 0.7059 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S15 | hard | completed | 59.0 | 2 | 0 | 0 | 2/2 |
| EXT-S16 | medium | completed | 162.1 | 3 | 0 | 0 | 2/3 |
| EXT-S17 | hard | completed | 45.4 | 0 | 0 | 0 | 0/0 |
| EXT-S18 | medium | completed | 50.2 | 6 | 0 | 0 | 7/7 |
| EXT-S19 | medium | completed | 136.6 | 6 | 0 | 0 | 6/6 |
| EXT-S20 | hard | completed | 15.2 | 0 | 0 | 0 | 0/0 |
| EXT-S21 | hard | completed | 96.9 | 2 | 0 | 0 | 5/5 |
| EXT-S22 | hard | completed | 108.6 | 2 | 0 | 0 | 0/5 |
| EXT-S23 | hard | completed | 123.5 | 2 | 0 | 0 | 1/5 |
| EXT-S24 | hard | completed | 141.9 | 2 | 0 | 0 | 1/5 |
| EXT-S25 | hard | completed | 205.5 | 2 | 0 | 0 | 5/5 |
| EXT-S26 | medium | completed | 369.3 | 2 | 0 | 0 | 4/4 |
| EXT-S27 | medium | completed | 119.8 | 2 | 0 | 0 | 4/4 |
| EXT-S28 | medium | completed | 94.8 | 0 | 7 | 0 | 0/11 |
| EXT-S29 | hard | completed | 274.7 | 7 | 0 | 0 | 5/11 |
| EXT-S30 | medium | completed | 273.0 | 6 | 1 | 0 | 3/8 |
| EXT-S31 | medium | completed | 30.7 | 1 | 0 | 0 | 0/2 |
| EXT-S32 | medium | completed | 23.2 | 1 | 0 | 0 | 0/1 |
| EXT-S33 | hard | completed | 23.7 | 0 | 1 | 0 | 0/1 |
| EXT-S34 | hard | completed | 43.1 | 1 | 0 | 0 | 0/2 |
| EXT-S35 | medium | completed | 25.9 | 1 | 0 | 0 | 0/1 |
| EXT-S36 | medium | completed | 25.8 | 1 | 0 | 0 | 0/1 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M05 | easy | 0.0 | 1 | 1 | 1.0 |
| CMP-M06 | medium | 0.0 | 7 | 7 | 1.0 |
| CMP-M07 | hard | 0.1 | 2 | 2 | 1.0 |
| CMP-M08 | hard | 0.0 | 4 | 0 | 0.0 |
| CMP-M09 | hard | 0.0 | 1 | 0 | 0.0 |
| CMP-M11 | hard | 0.0 | 2 | 2 | 1.0 |