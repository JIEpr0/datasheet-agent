# 评测报告：tuning-end

- 时间：2026-12-09 00:42:24
- split：tuning
- 模型：`RCH_SYS_YJQ_GLM_5`

## 汇总指标

| 指标 | 数值 |
|---|---|
| presence_precision | 1.0 |
| presence_recall | 1.0 |
| presence_f1 | 1.0 |
| strict_matches_total | 39 |
| relaxed_matches_total | 66 |
| gold_found_total | 98 |
| pred_found_total | 181 |
| strict_record_recall | 0.398 |
| strict_record_f1 | 0.2796 |
| relaxed_record_f1 | 0.4731 |
| intrinsic_hallucination_rate | 0.0 |
| neg_total | 3 |
| neg_fp | 0 |
| alignment_total | 8 |
| alignment_correct | 7 |
| alignment_accuracy | 0.875 |

## 分难度切片

| 难度 | 用例数 | 严格匹配 / 黄金记录 | Strict Recall | Strict Record F1 |
|---|---|---|---|---|
| easy | 4 | 4/5 | 0.8 | 0.5333 |
| medium | 6 | 13/29 | 0.4483 | 0.2453 |
| hard | 5 | 22/64 | 0.3438 | 0.2785 |

## 门槛判定

| 门槛 | 实测 | 达标 |
|---|---|---|
| 内在幻觉率 ≤ 1.0% | 0.0% | ✅ |
| Parameter Presence F1 ≥ 0.94 | 1.0000 | ✅ |
| Alignment Status Accuracy ≥ 0.90 | 0.8750 | ❌ |

## 单文档用例明细

| 用例 | 难度 | 状态 | 耗时s | TP | FN | FP | 严格匹配 |
|---|---|---|---|---|---|---|---|
| EXT-S01 | hard | completed | 600.0 | 9 | 0 | 0 | 11/14 |
| EXT-S02 | hard | completed | 341.5 | 8 | 0 | 0 | 8/11 |
| EXT-S03 | easy | completed | 136.1 | 2 | 0 | 0 | 2/2 |
| EXT-S04 | easy | completed | 158.2 | 1 | 0 | 0 | 1/1 |
| EXT-S05 | medium | completed | 79.8 | 2 | 0 | 0 | 2/2 |
| EXT-S06 | medium | completed | 343.0 | 7 | 0 | 0 | 8/11 |
| EXT-S07 | easy | completed | 14.1 | 1 | 0 | 0 | 0/1 |
| EXT-S08 | medium | completed | 104.3 | 1 | 0 | 0 | 0/1 |
| EXT-S09 | easy | completed | 13.0 | 1 | 0 | 0 | 1/1 |
| EXT-S10 | hard | completed | 304.0 | 9 | 0 | 0 | 3/32 |
| EXT-S11 | hard | completed | 111.9 | 1 | 0 | 0 | 0/7 |
| EXT-S12 | medium | completed | 25.7 | 1 | 0 | 0 | 0/3 |
| EXT-S13 | medium | completed | 86.3 | 1 | 0 | 0 | 0/4 |
| EXT-S14 | hard | completed | 55.5 | 0 | 0 | 0 | 0/0 |
| EXT-S37 | medium | completed | 269.0 | 8 | 0 | 0 | 3/8 |

## 多手册对比用例明细

| 用例 | 难度 | 耗时s | 对齐数 | 正确 | 准确率 |
|---|---|---|---|---|---|
| CMP-M01 | hard | 0.0 | 1 | 1 | 1.0 |
| CMP-M02 | medium | 0.0 | 5 | 4 | 0.8 |
| CMP-M03 | medium | 0.0 | 1 | 1 | 1.0 |
| CMP-M04 | hard | 0.0 | 1 | 1 | 1.0 |