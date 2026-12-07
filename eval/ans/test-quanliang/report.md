# 评测报告：test-quanliang

- 时间：2026-12-06 23:42:54
- split：test
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.8621 |
| presence_f1 | 0.9259 |
| strict_matches_total | 56 |
| relaxed_matches_total | 65 |
| gold_found_total | 89 |
| pred_found_total | 120 |
| strict_record_recall | 0.6292 |
| strict_record_f1 | 0.5359 |
| relaxed_record_f1 | 0.622 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 6 |
| neg_fp | 0 |
| alignment_total | 17 |
| alignment_correct | 12 |
| alignment_accuracy | 0.7059 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| medium | 11 | 27/48 | 0.5625 | 0.4779 |
| hard | 11 | 29/41 | 0.7073 | 0.6042 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.9259 | ❌ |
| Alignment Status Accuracy ≥ 0.90 | 0.7059 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S15 | hard | completed | 123.6 | 2 | 0 | 0 | 2/2 |
| EXT-S16 | medium | completed | 244.6 | 3 | 0 | 0 | 2/3 |
| EXT-S17 | hard | completed | 17.0 | 0 | 0 | 0 | 0/0 |
| EXT-S18 | medium | completed | 84.8 | 6 | 0 | 0 | 7/7 |
| EXT-S19 | medium | completed | 62.1 | 6 | 0 | 0 | 6/6 |
| EXT-S20 | hard | completed | 11.3 | 0 | 0 | 0 | 0/0 |
| EXT-S21 | hard | completed | 64.7 | 2 | 0 | 0 | 5/5 |
| EXT-S22 | hard | completed | 106.7 | 2 | 0 | 0 | 2/5 |
| EXT-S23 | hard | completed | 149.5 | 2 | 0 | 0 | 5/5 |
| EXT-S24 | hard | completed | 228.8 | 2 | 0 | 0 | 5/5 |
| EXT-S25 | hard | completed | 101.8 | 2 | 0 | 0 | 5/5 |
| EXT-S26 | medium | completed | 63.1 | 2 | 0 | 0 | 4/4 |
| EXT-S27 | medium | completed | 47.3 | 2 | 0 | 0 | 4/4 |
| EXT-S28 | medium | completed | 158.6 | 3 | 4 | 0 | 0/11 |
| EXT-S29 | hard | completed | 152.1 | 7 | 0 | 0 | 5/11 |
| EXT-S30 | medium | completed | 87.8 | 4 | 3 | 0 | 4/8 |
| EXT-S31 | medium | completed | 49.3 | 1 | 0 | 0 | 0/2 |
| EXT-S32 | medium | completed | 28.7 | 1 | 0 | 0 | 0/1 |
| EXT-S33 | hard | completed | 19.2 | 0 | 1 | 0 | 0/1 |
| EXT-S34 | hard | completed | 36.1 | 1 | 0 | 0 | 0/2 |
| EXT-S35 | medium | completed | 37.1 | 1 | 0 | 0 | 0/1 |
| EXT-S36 | medium | completed | 29.4 | 1 | 0 | 0 | 0/1 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M05 | easy | 0.0 | 1 | 0 | 0.0 |
| CMP-M06 | medium | 0.0 | 7 | 7 | 1.0 |
| CMP-M07 | hard | 0.0 | 2 | 2 | 1.0 |
| CMP-M08 | hard | 0.0 | 4 | 1 | 0.25 |
| CMP-M09 | hard | 0.0 | 1 | 0 | 0.0 |
| CMP-M11 | hard | 0.0 | 2 | 2 | 1.0 |