# 热特性封装模板与 Skill 精简优化合入说明 --yj

## 一、分支与提交基线

- **源分支**：`feat/thermal-package`（基于 `codex/parallel-evidence-workflows@ca3b413` 切出）
- **有效改动提交**（共 5 笔，按时间顺序）：
  1. `d7291e9` — 新增 `thermal_package` 模板、热阻/长度量纲归一化及热特性/封装章节定位，同步契约与单测
  2. `ef4e576` — 放行无打开密码的只读权限加密 PDF
  3. `abf99a3` — 消除表格标记与 LaTeX 格式差异导致的引文替换告警误报
  4. `b682299` — 精简 `datasheet-reader` Skill 工作流与参数抽取规范，客户端新增 `--body` 内联传参
  5. `2f0d9e8` — 补齐封装尺寸通用别名与长概览文本关键词召回、完善引文与纯文本冲突判定、修正 Skill 调用示例
- **注意跳过**：提交 `db1d315` 为测试过程误提交的 `.agents/skills/datasheet-reader/.runs/` 临时记录，**合入主分支或打包 Skill 时请跳过该提交或移除 `.runs/` 目录**（否则会被 `deployment/package_datasheet_skill.py` 打进压缩包）。

## 二、后端改动概览

### 1. 新增热特性与封装外形模板及单位归一化

面向单板热设计器件信息表抽取场景，扩展了模板、物理量纲与对应契约：

- **`src/datasheet_agent/extraction/profiles.py`**
  - 新增第 7 套内置模板 `thermal_package`（12 项参数：`package_type`、`package_length`、`package_width`、`package_height`、`package_height_tolerance`、`operating_temperature`、`tc_max`、`tj_max`、`r_theta_jt`、`r_theta_jc`、`r_theta_jb`、`r_theta_ja`），内置标准参数扩充至 40 项。
  - 为 `package_length` / `package_width` / `package_height` 补齐 `Body size`、`Part size`、`Dimensions`、`Max height` 等通用别名并允许 `OTHER` 域，覆盖首页概览表与封装图标题写法。
- **`src/datasheet_agent/extraction/models.py`、`src/datasheet_agent/mcp/inputs.py`、`src/datasheet_agent/extraction/normalizer.py`**
  - 新增 `THERMAL_RESISTANCE`（`°C/W`、`K/W`、`°C/mW` → `C/W`）和 `LENGTH`（`mm`、`um`、`cm`、`m`、`mil`、`inch` → `mm`）两个量纲。
  - 行内单位正则支持带 `/` 的复合单位（如 `2.1 °C/W`）；修复表达式清洗中 `\times` / `\cdot` 处理；在已有 `min`/`max` 时清理冗余的 `nominal="±X"`。
- **契约文件同步**
  - 同步更新 `doc/mcp-tools.yaml`、`.agents/skills/datasheet-reader/references/openapi.json` 及 `.agents/skills/datasheet-reader/references/api.md`（若合入目标分支有更新 FastAPI 模型，合入后可重跑 `deployment/export_skill_openapi.py` 刷新快照）。

### 2. 章节定位与召回补充

- **`src/datasheet_agent/extraction/locator.py`**
  - 扩展 `THERMAL_CHARACTERISTICS` 与 `PACKAGE_ORDERING` 标题识别规则（`Thermal Metrics`、`Package Outline`、`Mechanical Drawings`、`Outline Dimensions` 等），支持按包含 `thermal` 的表头自动重分类，并将 `THERMAL_CHARACTERISTICS` 纳入 `table + text` 联合读取。
  - 保持原有 `OTHER` 域表格及短小节（`<= 15` 块）逻辑不变；仅对原本直接跳过的 `OTHER` 长纯文本节（`> 15` 块，如 `1 Overview` / `Features`）新增 `keyword_only` 筛选通道，只保留命中目标参数关键词的行。

### 3. PDF 入库权限兼容

- **`src/datasheet_agent/ingestion/storage.py`、`src/datasheet_agent/ingestion/legacy.py`**
  - 对仅设置编辑/打印权限保护、无用户打开密码的 PDF，增加 `reader.decrypt("")` 校验并放行；真正需要打开密码的加密 PDF 仍继续拒绝。

### 4. 校验告警与冲突判定收敛

- **`src/datasheet_agent/extraction/normalizer.py`**
  - 引文校验仍统一回填真实原文 `chunk.text[:240]`，但 `_quote_matches_chunk` 忽略 MinerU 表格前缀、缩写末尾句点及 LaTeX/希腊字母差异（`θ`/`\theta`、`ψ`/`\psi`、`µ`/`\mu`、`Ω`/`\Omega`），比对时拼入 `row_text`、`table_title`、`column_headers` 与章节标题；仅对无原文依据的编造引文记录 `evidence_quote_replaced_with_source`。
  - 对 `ParameterDimension.TEXT` 且 `value_type == ValueType.TEXT` 的纯文本参数（如 `package_type` 在不同页出现简称/全称）不再误标 `conflict=true`；数值、范围、表达式以及能解析出数值的自由参数继续保持严格冲突判定。

## 三、Skill 与客户端改动及合并取舍建议

### 1. 本分支对 Skill 的改动

- **`.agents/skills/datasheet-reader/scripts/datasheet_client.py`**
  - `request` 子命令新增可选 `--body '<json>'` 内联参数（与 `--body-file` 互斥），短请求无需每次先落盘临时 JSON 文件。
- **`.agents/skills/datasheet-reader/SKILL.md` & `references/parameters.md`**
  - **减少前置试错与冗余步骤**：解释器优先 `.venv/bin/python` / conda 并一次选定全程复用；`/health/ready` 每会话仅查一次；内置 7 套模板与 40 个标准 key 速查表，避免每次抽取前都调 `GET /v1/parameter-profiles`；常规问答默认直接读标准输出作答，不强制写 `--output` 或 `.runs/` 文件。
  - **分级核验（避免过度回读）**：`status == "found"`、`conflict == false` 且无 `value_not_verbatim_in_cited_chunk` / `ordering_violation` 时，直接采信接口返回的数值与自带 `evidence` 出表，不再额外调 `GET outline`、`sections:read` 或逐条 `GET /v1/evidence`；仅针对上述高危异常定向回读，仅针对 `not_found` / `ambiguous` 补查一次 `POST /v1/search:batch`。
  - **修正客户端调用示例**：明确查询参数必须用 `--query expected_document_id=<id>`（禁止把 `?` 拼进路径触发 `invalid_route`），并补充 `POST /v1/search:batch` 的标准 `--body` 示例避免 422。

### 2. 合并取舍说明

因为两边可能都对 `.agents/skills/datasheet-reader/` 下文档做了调整，合入 Skill 文档时建议**按“简洁、少无效往返”的原则做合理取舍**，不必强行保留两边的全部步骤：

- **建议保留**：`--body` 内联传参、模板/标准 key 内置速查表、分级核验（干净 `found` 直接采信，不逐条回读）、`--query` 与 `search:batch` 准确示例、常规问答默认不落盘 `.runs/`。
- **可按主分支最新口径统一**：如果有新增的鉴权、格式验收或 SRM 相关约定，以主分支最新规范为准合并，尽量控制整体流程简洁，不叠加重复的预检和全量复核步骤。

## 四、测试与合入验证

### 新增/更新的单测

- `tests/extraction/test_normalizer_and_locator.py`：热特性/封装模板与量纲归一化、引文格式匹配与编造拦截、纯文本 vs 自由数值冲突判定、`OTHER` 长文本节关键词召回。
- `tests/extraction/test_service_persistence.py`：内置模板总数断言更新为 `7`。
- `tests/ingestion/test_storage.py`：无打开密码只读权限 PDF 放行测试。
- `tests/integration/test_datasheet_skill.py`：`--body` 内联传参与 `--body-file` 互斥校验测试。

### 合入参考命令（跳过 `.runs/` 提交）

```bash
# 方式：按有效提交 cherry-pick（跳过 db1d315），Skill 文档冲突处按第三节原则取舍
git cherry-pick d7291e9 ef4e576 abf99a3 b682299 2f0d9e8

# 若合入后 OpenAPI 模型有变化，按需刷新 Skill 快照
uv run python deployment/export_skill_openapi.py

# 验证无 DB 依赖的核心单测（有 DATASHEET_TEST_DATABASE_URL 时可全量跑 pytest）
uv run pytest tests/extraction/ --ignore=tests/extraction/test_service_persistence.py \
  tests/ingestion/test_storage.py tests/integration/test_datasheet_skill.py -q
```

### 说明（未改动项）

- 本分支未修改 `.env`。
- `component_code` 仍保持 12 位纯数字校验（待确认公司 SRM 是否支持含字母物料编码后再统一调整）。
