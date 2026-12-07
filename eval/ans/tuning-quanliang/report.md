# 评测报告：tuning-quanliang

- 时间：2026-12-06 21:11:25
- split：tuning
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 0.8654 |
| presence_f1 | 0.9278 |
| strict_matches_total | 40 |
| relaxed_matches_total | 48 |
| gold_found_total | 98 |
| pred_found_total | 165 |
| strict_record_recall | 0.4082 |
| strict_record_f1 | 0.3042 |
| relaxed_record_f1 | 0.365 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 3 |
| neg_fp | 0 |
| alignment_total | 8 |
| alignment_correct | 7 |
| alignment_accuracy | 0.875 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| easy | 4 | 4/5 | 0.8 | 0.4211 |
| medium | 6 | 13/29 | 0.4483 | 0.3333 |
| hard | 5 | 23/64 | 0.3594 | 0.2771 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 0.9278 | ❌ |
| Alignment Status Accuracy ≥ 0.90 | 0.8750 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S01 | hard | completed | 600.0 | 9 | 0 | 0 | 12/14 |
| EXT-S02 | hard | completed | 298.6 | 8 | 0 | 0 | 8/11 |
| EXT-S03 | easy | completed | 111.5 | 2 | 0 | 0 | 2/2 |
| EXT-S04 | easy | completed | 67.1 | 1 | 0 | 0 | 1/1 |
| EXT-S05 | medium | completed | 103.8 | 2 | 0 | 0 | 2/2 |
| EXT-S06 | medium | completed | 139.0 | 7 | 0 | 0 | 8/11 |
| EXT-S07 | easy | completed | 29.7 | 1 | 0 | 0 | 1/1 |
| EXT-S08 | medium | completed | 32.8 | 0 | 1 | 0 | 0/1 |
| EXT-S09 | easy | completed | 15.0 | 1 | 0 | 0 | 0/1 |
| EXT-S10 | hard | completed | 194.7 | 6 | 3 | 0 | 3/32 |
| EXT-S11 | hard | completed | 148.2 | 1 | 0 | 0 | 0/7 |
| EXT-S12 | medium | completed | 23.3 | 1 | 0 | 0 | 0/3 |
| EXT-S13 | medium | completed | 103.5 | 1 | 0 | 0 | 0/4 |
| EXT-S14 | hard | completed | 46.3 | 0 | 0 | 0 | 0/0 |
| EXT-S37 | medium | completed | 120.6 | 5 | 3 | 0 | 3/8 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M01 | hard | 0.0 | 1 | 1 | 1.0 |
| CMP-M02 | medium | 0.0 | 5 | 4 | 0.8 |
| CMP-M03 | medium | 0.0 | 1 | 1 | 1.0 |
| CMP-M04 | hard | 0.0 | 1 | 1 | 1.0 |