# 评测报告：test-addomain-v2

- 时间：2026-12-08 09:24:16
- split：test
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.8966 |
| presence_f1 | 0.9455 |
| strict_matches_total | 58 |
| relaxed_matches_total | 71 |
| gold_found_total | 89 |
| pred_found_total | 192 |
| strict_record_recall | 0.6517 |
| strict_record_f1 | 0.4128 |
| relaxed_record_f1 | 0.5053 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 6 |
| neg_fp | 0 |
| alignment_total | 17 |
| alignment_correct | 15 |
| alignment_accuracy | 0.8824 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| medium | 11 | 27/48 | 0.5625 | 0.3529 |
| hard | 11 | 31/41 | 0.7561 | 0.4844 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.9455 | ✅ |
| Alignment Status Accuracy ≥ 0.90 | 0.8824 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S15 | hard | completed | 214.1 | 2 | 0 | 0 | 2/2 |
| EXT-S16 | medium | completed | 143.2 | 3 | 0 | 0 | 2/3 |
| EXT-S17 | hard | completed | 36.5 | 0 | 0 | 0 | 0/0 |
| EXT-S18 | medium | completed | 56.8 | 6 | 0 | 0 | 7/7 |
| EXT-S19 | medium | completed | 57.1 | 6 | 0 | 0 | 6/6 |
| EXT-S20 | hard | completed | 31.5 | 0 | 0 | 0 | 0/0 |
| EXT-S21 | hard | completed | 62.8 | 2 | 0 | 0 | 5/5 |
| EXT-S22 | hard | completed | 166.2 | 2 | 0 | 0 | 5/5 |
| EXT-S23 | hard | completed | 142.0 | 2 | 0 | 0 | 4/5 |
| EXT-S24 | hard | completed | 260.7 | 2 | 0 | 0 | 5/5 |
| EXT-S25 | hard | completed | 122.9 | 2 | 0 | 0 | 5/5 |
| EXT-S26 | medium | completed | 600.0 | 2 | 0 | 0 | 4/4 |
| EXT-S27 | medium | completed | 444.9 | 2 | 0 | 0 | 4/4 |
| EXT-S28 | medium | completed | 45.2 | 2 | 5 | 0 | 0/11 |
| EXT-S29 | hard | completed | 460.0 | 7 | 0 | 0 | 5/11 |
| EXT-S30 | medium | completed | 271.5 | 6 | 1 | 0 | 4/8 |
| EXT-S31 | medium | completed | 55.4 | 1 | 0 | 0 | 0/2 |
| EXT-S32 | medium | completed | 26.0 | 1 | 0 | 0 | 0/1 |
| EXT-S33 | hard | completed | 31.5 | 1 | 0 | 0 | 0/1 |
| EXT-S34 | hard | completed | 66.6 | 1 | 0 | 0 | 0/2 |
| EXT-S35 | medium | completed | 30.2 | 1 | 0 | 0 | 0/1 |
| EXT-S36 | medium | completed | 33.7 | 1 | 0 | 0 | 0/1 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M05 | easy | 28.8 | 1 | 1 | 1.0 |
| CMP-M06 | medium | 0.0 | 7 | 7 | 1.0 |
| CMP-M07 | hard | 0.1 | 2 | 2 | 1.0 |
| CMP-M08 | hard | 0.0 | 4 | 2 | 0.5 |
| CMP-M09 | hard | 0.0 | 1 | 1 | 1.0 |
| CMP-M11 | hard | 48.4 | 2 | 2 | 1.0 |