# 评测报告：test-blind

- 时间：2026-12-06 10:13:26
- split：test
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.6897 |
| presence_f1 | 0.8163 |
| strict_matches_total | 9 |
| gold_found_total | 0 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 6 |
| neg_fp | 0 |
| alignment_total | 0 |
| alignment_correct | 0 |
| alignment_accuracy | 0.2353 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.8163 | ❌ |
| Alignment Status Accuracy ≥ 0.90 | 0.2353 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S15 | hard | completed | 79.6 | 2 | 0 | 0 | 2 |
| EXT-S16 | medium | completed | 64.4 | 3 | 0 | 0 | 1 |
| EXT-S17 | hard | completed | 33.7 | 0 | 0 | 0 | 0 |
| EXT-S18 | medium | completed | 52.4 | 6 | 0 | 0 | 4 |
| EXT-S19 | medium | completed | 227.3 | 6 | 0 | 0 | 1 |
| EXT-S20 | hard | completed | 28.5 | 0 | 0 | 0 | 0 |
| EXT-S21 | hard | completed | 38.1 | 2 | 0 | 0 | 0 |
| EXT-S22 | hard | completed | 305.5 | 2 | 0 | 0 | 0 |
| EXT-S23 | hard | completed | 120.1 | 2 | 0 | 0 | 0 |
| EXT-S24 | hard | completed | 119.5 | 2 | 0 | 0 | 0 |
| EXT-S25 | hard | completed | 187.4 | 2 | 0 | 0 | 0 |
| EXT-S26 | medium | completed | 370.4 | 2 | 0 | 0 | 0 |
| EXT-S27 | medium | completed | 116.1 | 2 | 0 | 0 | 0 |
| EXT-S28 | medium | completed | 84.3 | 0 | 7 | 0 | 0 |
| EXT-S29 | hard | failed | 444.7 | 0 | 7 | 0 | 0 |
| EXT-S30 | medium | completed | 71.8 | 3 | 4 | 0 | 1 |
| EXT-S31 | medium | completed | 31.5 | 1 | 0 | 0 | 0 |
| EXT-S32 | medium | completed | 23.6 | 1 | 0 | 0 | 0 |
| EXT-S33 | hard | completed | 20.8 | 1 | 0 | 0 | 0 |
| EXT-S34 | hard | completed | 21.3 | 1 | 0 | 0 | 0 |
| EXT-S35 | medium | completed | 20.2 | 1 | 0 | 0 | 0 |
| EXT-S36 | medium | completed | 54.1 | 1 | 0 | 0 | 0 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M05 | easy | 50.6 | 1 | 0 | 0.0 |
| CMP-M06 | medium | 0.0 | 7 | 2 | 0.286 |
| CMP-M07 | hard | 0.1 | 2 | 0 | 0.0 |
| CMP-M08 | hard | 228.5 | 4 | 0 | 0.0 |
| CMP-M09 | hard | 0.0 | 1 | 0 | 0.0 |
| CMP-M11 | hard | 35.1 | 2 | 2 | 1.0 |