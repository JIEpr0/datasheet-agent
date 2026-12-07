# 外部单手册评测：实验登记与对比规则

本目录同时存在多轮实验，**不同 `run_type` 的分数不能直接比较**。每次运行会在同目录
追加一行 `runs.jsonl`（report / run_type / gold_version / git_commit / model / cases），
完整报告里也写入了这些字段。

## run_type 约定

| run_type | 含义 | 允许的结论 |
|---|---|---|
| `original_eval` | 首次完整评测（冻结基线） | 只能作为"改动前"参照 |
| `rejudge_only` | 答案不变，只重算证据选择/重跑裁判 | 只能说明"选证/裁判"影响，不能说明模型或解析变好 |
| `rerun_agent` | 重新跑 Agent（解析/索引/提示词任一变化） | 与同 `gold_version` 的 `original_eval` 对比 |
| `gold_modified` | 金标改动后重跑 | 必须同时报告"金标修改带来的分数变化" |

## 已登记实验

| 实验 | run_type | 金标版本 | 代码 | 说明 |
|---|---|---|---|---|
| `frozen-2026-12-04/` | original_eval | 2026-11-30（上游原样） | 9615505 | 90 题冻结基线：80 pass / 10 partial / 0 fail（含 g061 修标后复判） |
| `rejudge-evidence-fix.json` | rejudge_only | 2026-12-04-corrected | 0da9390 前后 | 11 道非通过题只换证据选择：11/11 转 pass；**不作正式分** |
| `external-targeted-validation.md` | rerun_agent | 2026-12-04-corrected | 454827a 前后 | 选证 + 表格修复后定向重跑 11 题：11/11 pass |
| `external-datasheet-rag-mineru-v2.json` | rerun_agent | 2026-12-04-corrected | 2528557 | 选证+表格修复后全量：87 pass / 3 partial / 0 fail；citation 3.578 |
| `external-structured-2026-12-07.json` | rerun_agent | 2026-12-04-corrected | bc0c97a | 结构化索引迁移 A 轮：90 pass / 0 partial；citation 3.533；元数据不全（`started_at` 为合并脚本默认值） |
| `external-structured-2026-12-07-b.json` | rerun_agent | 2026-12-04-corrected | bc0c97a | 结构化索引迁移 B 轮（独立重复）：90 pass / 0 partial；citation 3.500；同答案重判仍 90/90 |
| `external-structured-2026-12-07-strict.json` | rerun_agent | 2026-12-04-corrected | ff27458 | 严格提示词（同索引单变量）：90 pass / 0 partial；citation 3.844（+0.344）；篇幅 −13%；已设为默认 |

## 对比时必须固定的变量

同一组对比里，以下必须一致，否则只能并列展示、不能作差：

1. `gold_version`；
2. Agent 提示词（2026-12-07 起默认严格；`DATASHEET_STRICT_ANSWER=0` 回放旧基线）；
3. 解析器与档位（见 `dataset/external/datasheet-rag/parse_manifest.json`）；
4. 归一化代码（报告里的 `normalizer_sha`）；
5. 裁判模型与代码（`judge_model` / `judge_code_sha`）；
6. 索引产物版本（重建索引后 chunk id 会变）。

## 子集拆分

全量报告需同时给出以下子集的指标，避免把不同来源的收益混在一起：

- **金标修改子集**：`gold_modified_ids`（5 题）；
- **兜底解析子集**：ADS131M04（1 题，`parser=pdftotext`，不受 `tables.py` 修复影响）；
- **表格类子集**：题目依赖电气参数表的 case；
- **legacy-md 子集**：全部外部集样本当前都是 legacy 导入、`page=null`，迁移 MinerU 结构化产物后再拆。

## 当前已知偏差

- 裁判窗口最多 20 条证据、每条 3000 字符，引用多的题会被截断（报告中 `judge_evidence_dropped`）。
- 拒答题正确但通常没有可引用证据，citation 低分属预期。
- 裁判偶发 JSON/Schema 失败，重试后通过；失败类型与原始输出已记录在 `judge_error`。
- 裁判对同一答案的 citation 有 ±1 波动（同答案重判 18/90 题差 1 分），
  两组实验的 citation 均值差 <0.1 时不应下"变好/变差"的结论。
- 报告里的 `system_prompt`/`prompt_sha256` 记录**生效**提示词；2026-12-07 之前的报告只记基础提示词。
