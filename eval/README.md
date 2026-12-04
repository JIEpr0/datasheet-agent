# `eval/` — 器件手册参数抽取评测目录

本目录存放 `datasheet-agent` **参数抽取与多手册对比**功能的完整评测方案与固定黄金评测集（所有数据均基于本地 `pdf-example/` 真实器件手册核验生成）。

## 1. 目录结构

| 文件 | 说明 |
| :--- | :--- |
| [`参数抽取评测方案.md`](./参数抽取评测方案.md) | 详细评测设计文档：涵盖论文方法借鉴（MDPI 2026 & Cutrupi et al. 2026 & ExtractBench）、数据集防泄漏分层、6 层指标体系（含内在/外在双层幻觉率与嵌套 JSON 集合 Jaccard）、二分匹配与表达式等价打分细则、基线/消融实验、`E1`–`E12` 错误归因分类及分级发版准入门槛。 |
| [`golden_extraction_dataset.yaml`](./golden_extraction_dataset.yaml) | 机器可读的固定黄金评测集：定义 34 份核验 PDF、37 个单文档抽取用例（119 条参数断言、187 条条件记录）与 11 个多手册对比用例（26 条对齐断言），明确给出每条用例的**执行请求载荷、测试目标、标准答案、页码/章节/原文引证与核验来源**。 |

## 2. 黄金评测集统计概览

| 维度 | 统计详情 |
| :--- | :--- |
| **覆盖语料** | 9 个器件组、**34 份实测 PDF**（均已通过真实文件 SHA-256 校验；`q009` 为 `.docx` 已显式排除并改用交叉 PDF 负样本 + `q007` 硬负样本替代） |
| **数据划分（按物料号严格防泄漏）** | `tuning` 调优集：4 组 / 14 份 PDF（`q001/q002/q003/q007`）；`test` 冻结盲测集：5 组 / 20 份 PDF（`q005/q008/q011/q019/q020`） |
| **单文档抽取用例** | **37 个用例**（`tuning` 15 个 / `test` 22 个；难度分布：`easy` 4 / `medium` 17 / `hard` 16）；含 **119 条参数断言**（正样本 110 / 负样本 9）、**187 条条件级黄金记录** |
| **多手册对比用例** | **11 个用例**（`same_component_verify` 9 个 + `cross_device_compare` 2 个；`tuning` 4 / `test` 6 / 跨集选型矩阵 1），含 **26 条跨文档对齐断言** |
| **模板覆盖** | 100% 覆盖全部 **6 套内置模板**（`ldo`、`mosfet`、`logic_interface`、`crystal`、`fuse`、`generic_ic`）+ **`custom_parameters`** 自定义参数 |
| **答案核验溯源** | `direct_pdf_read`（直接视觉逐页核验 PDF）：8 个核心全模板多参数用例；`verification_json_triple_checked`（三方盲核记录）：29 个用例 |

## 3. `golden_extraction_dataset.yaml` 核心字段说明

- **`documents.<doc_alias>`**：
  - `pdf_path`：相对于 `pdf-example/` 的原始 PDF 路径；
  - `sha256` & `expected_document_id`：遵循 `src/datasheet_agent/ingestion/service.py` 中的确定性 ID 规则 `doc-<sha256[:32]>`，远端入库后可直接精确匹配，无需人工查表；
  - `split`、`document_regime`、`language`：用于分集、分文档形态、分语种切片汇报。
- **`single_document_cases[]`**：
  - `execution`：直接对应 `POST /v1/parameter-extractions` 的合法请求体（严格遵循 `ParameterExtractionRequest` Pydantic 契约）；
  - `expected_parameters.<parameter_key>`：包含 `expected_status`（`found`/`not_found`）、`expected_domains`、`canonical_unit`、`anti_distractor_note`（对抗干扰项提示）以及 `expected_records[]`（原文值/单位、归一化数值/表达式、核心条件 `key_conditions`、适用型号 `applicable_mpn`、黄金页码/章节/原文引证）。
- **`multi_document_cases[]`**：
  - `execution`：直接对应 `POST /v1/parameters:compare` 的合法请求体（遵循 `ParameterCompareRequest`）；
  - `expected_alignments.<parameter_key>`：预期 `alignment_status`（`consistent`/`conditional_difference`/`conflict`/`partial_missing`/`all_missing`）及核验摘要。

## 4. 远端执行建议

1. 将 `pdf-example/` 中 `documents` 列出的 34 份 PDF 上传至远端 `datasheet-agent` 服务并等待 `status == ready`（上传后生成的 `document_id` 将与 `expected_document_id` 完全一致）。
2. 先在 `tuning` 子集上跑通基线（可顺带运行 `B0`/`B1`/`B2` 消融与 `M-Full` 对比）并按 [`参数抽取评测方案.md`](./参数抽取评测方案.md) 中的 `E1`–`E12` 错误码定位与修复问题。
3. 修复收敛后，在冻结的 `test` 子集上执行客观盲测，对照方案第 6.2 节准入门槛表输出最终评测报告。
