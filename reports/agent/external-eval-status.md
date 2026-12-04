# 外部单手册评测：9 项问题状态（滚动更新）

更新：2026-12-04 18:35
冻结基线：`reports/agent/frozen-2026-12-04/`（tag `baseline-single-90-2026-12-04`，80 pass / 10 partial / 0 fail）
最新回归：`reports/agent/external-datasheet-rag-mineru-v2-analysis.md`（87 pass / 3 partial / 0 fail，96.7%）

| # | 问题 | 状态 | 已完成 | 待做 |
|---|---|---|---|---|
| 1 | 评测口径混杂 | 部分 | 报告写 `run_type`/`gold_version`/`git_commit`/`normalizer_sha`/`judge_code_sha`；`runs.jsonl` 逐次登记；对比规则见 `reports/agent/README.md` | 历史报告回填元数据；按 run_type 分目录归档 |
| 2 | 证据漏送 Judge | 已解决 | 合并保留完整路径+叶子名；匹配去 `*`/`§`；报告记录取到/送入/未匹配 id；g061 选中 2→6 | 同名章节歧义可用页码消歧（依赖 #5） |
| 3 | 表格列属性 | 部分 | 跨列数值只落一列；合成单测 + OPA188 真实片段回归；9 例与 PDF 原文抽验；ADS131M04 在 `parse_manifest.json` 单列 | 全量逐行核验（需 `middle_json` 的列位/bbox） |
| 4 | 回答过度展开 | 部分 | 严格提示词已写，`DATASHEET_STRICT_ANSWER=1` 开启；汇总区分"核心错"与"附加/引用型" partial | 开启后的对照实验（需配额） |
| 5 | 页码/结构丢失 | 部分 | 解压保留结构化产物；legacy 导入接入；36 份已重解析完成；NCP1117 实测 `page=3/5/1` | 结构化迁移作为下一轮独立实验；ADS131M04 无产物仍 legacy |
| 6 | MinerU 稳定性 | 部分 | 严格模式、>100 页分段、串行、可取消；`.meta.json` 版本键 + `--force-reparse`；兜底来源清单；配额看门狗 | worker 心跳/排队告警；服务端仍需人工重启 |
| 7 | 金标版本 | 部分 | `gold_version`、`gold_modified_ids`（5 题）、`gold_corrections.md`（原值/新值/依据） | 修改人字段；金标版本切换脚本 |
| 8 | Judge 不稳定 | 部分 | 原始输出片段 + 失败类型；逐题 `judge_status`；`judge_failure_rate`；证据按相关度排序防 20 条窗口挤掉 | 失败率阈值告警/阻断 |
| 9 | 11 例不能下结论 | 已完成（全量替代） | 全量 90 题回归完成：87 pass / 3 partial / 0 fail；10 道旧 partial 转 pass，3 道退步（1 道为裁判波动） | 逐题复核退步题；结构化/严格提示词两轮独立实验 |

## 当前状态

1. 全量回归已完成（18:32）：87/90，citation 3.578；剩余 3 道 partial 中 2 道是过度展开、1 道是裁判波动。
2. 36 份重解析与结构化产物已就绪，结构化入库迁移待作为独立实验执行。
3. 裁判波动已实证（g041 同答案重判 pass），单轮分需标注不确定性。

## 下一步顺序

1. 配额恢复 → 全量 90 题回归（`run_type=rerun_agent`，固定 gold_version/提示词/解析器）；
2. 对比冻结基线：整体 + 四个子集（金标修改、兜底解析、表格类、legacy-md）；
3. 开启 `DATASHEET_STRICT_ANSWER=1` 单独跑一轮，量化"回答过度展开"的影响；
4. MinerU 恢复后重解析 37 份（保留结构化产物）→ 重建索引 → 验证页码与 bbox 是否进入证据。
