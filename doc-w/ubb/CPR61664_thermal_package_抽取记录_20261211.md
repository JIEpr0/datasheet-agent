# CPR61664 (Toucan x16 Gen6) 封装与温度参数抽取记录

- **时间**：2026-12-11（Asia/Shanghai）
- **服务**：datasheet-agent REST API（DATASHEET_API_BASE_URL=http://127.0.0.1:8001）
- **技能**：datasheet-reader（器件手册解读），`thermal_package` 模板子集（仅传 `parameter_keys` 6 项，不整包拉取）

## 一、手册信息

| 项目 | 值 |
|---|---|
| 原始文件 | `runtime/ubb-case/CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf`（43 页，SHA-256 `ba1f9764…`） |
| document_id | `doc-ba1f9764100828d27d5375596e01e1d2`（本次实际入库，非复用；MinerU 任务 `job_9d00d6fa9344c760e7471a1d`） |
| 解析产物 | markdown/chunks 等 6 类齐备，chunk_count = 570 |
| 抽取任务 | `ext-3a7b87e36767409d`（POST /v1/parameter-extractions，wait=false，异步轮询约 189 s 完成） |
| 适用型号 | CPR61664（订货号 CPR61664-A1-ACKY，Part size 8.9 × 22.8 mm） |

## 二、提问

> 本次服务地址为 DATASHEET_API_BASE_URL=http://127.0.0.1:8001
> 请使用器件手册解读技能，上传（如已入库请复用）runtime/ubb-case/CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf，
> 等待就绪后调用参数抽取接口，按 parameter_keys: ["package_type", "package_length", "package_width", "package_height", "operating_temperature", "tj_max"]，
> 输出结构化表格并附测试条件、页码与原文证据。

## 三、回复（6 项参数抽取结果）

### 主表

| # | 参数 | 原值（Min / Typ / Max / Nominal） | 归一化值 | 测试条件 / 口径 | 引用 | 原文摘录 |
|---|------|--------------------------------|---------|----------------|------|---------|
| 1 | 封装类型 `package_type` | 未提供 | — | 全文文本无封装命名（间接证据：§2.2 Ball Map 焊球布局、机械图"回流后最大焊球直径处测量"注释 → 焊球类 BGA 封装） | （经 search:batch 补查，无文本证据，不编造） | — |
| 2 | 封装长度 `package_length` | — / — / — / **22.8 mm** | 22.8 mm | Table 8 Ordering Information；订货号 CPR61664-A1-ACKY；Part size 按宽×长惯例拆分，手册未逐项标注 W/L；单位 mm（§2.3 声明 All dimensions are in millimeters） | [CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf p.42; chunk-eb7dfba4cab2c02c8fcfebee] | "Table: 8 Ordering Information — Part size: \| CPR61664-A1-ACKY: **8.9 x 22.8 mm**" |
| 3 | 封装宽度 `package_width` | — / — / — / **8.9 mm** | 8.9 mm | 同上 | [CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf p.42; chunk-eb7dfba4cab2c02c8fcfebee] | 同上 |
| 4 | 封装高度 `package_height` | 未提供 | — | 数值仅存在于 §2.3 机械图 Figure 2-2/2-3 图片内（p.18），解析文本无可抽取数值；注释仅说明高度含焊球、以回流后最大焊球直径处为测量基准 | （经 search:batch 补查，无文本证据，不补 0、不估算） | — |
| 5 | 工作温度 `operating_temperature` | **0 / — / 105 °C**（T_J） | 0 ~ 105 ℃ | 结温（T_J，junction）；Table 3-5 推荐工作条件（推荐工作范围，非绝对最大额定）；适用 CPR61664 | [CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf p.20; chunk-2a722dc59c46ca4ec2aa346b] | "Symbol: T_J \| Parameter: Junction Temperature \| Min: 0 \| Max: 105 \| Unit: °C" |
| 6a | 最高结温 `tj_max`（绝对最大额定口径） | — / — / **125 °C** / — | 125 ℃ (abs max) | Table 3-1 Absolute Maximum Ratings（应力额定，非功能条件）；适用 CPR61664 | [CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf p.19; chunk-130eaeae397b41d9ab13eaf0] | "Symbol: T_J \| Parameter: Junction Temperature \| Max: 125 \| Unit: °C" |
| 6b | 最高结温 `tj_max`（推荐工作口径） | — / — / **105 °C** / — | 105 ℃ | Table 3-5 推荐工作条件（持续工作允许结温）；长稳设计按 105 °C | [CPR61664_Toucan_x16_Gen6_Prelim_Spec.pdf p.20; chunk-2a722dc59c46ca4ec2aa346b] | 同第 5 行 |

### 口径与核验说明

- **口径隔离**：本册温度仅按结温 T_J 给出两套独立口径，按"推荐工作 vs 绝对最大额定"分列、不混算——绝对最大额定 Tj = 125 °C（p.19）；推荐工作结温范围 0–105 °C（p.20）。
- **W/L 拆分假设**："Part size: 8.9 x 22.8 mm" 按"宽 × 长"惯例拆为 width=8.9 mm、length=22.8 mm；手册原文未逐项标注，如需严格口径建议核对机械图 Figure 2-2/2-3（p.18）。

### 缺失项与冲突核验说明

| 项目 | 说明 |
|---|---|
| 未找到（手册文本确实未提供） | `package_type`：全文无封装代号（如 FCBGA-xxxx）；`package_height`：高度数值嵌于 p.18 机械图图片内，解析文本无逐字数值。均按规则不做编造、不补 0。 |
| 严重警告（已定向回读核实） | `package_length`(22.8)、`package_width`(8.9) 两条带 `evidence_quote_replaced_with_source`，回读 `chunk-eb7dfba4cab2c02c8fcfebee`（p.42，Table 8 Ordering Information）原文行逐字为 "8.9 x 22.8 mm"，与返回值一致，采信。 |
| 直接采信 | `operating_temperature`(0–105 °C)、`tj_max`(125 °C abs max)、`tj_max`(105 °C 推荐口径) 均无 conflict、无严重警告，按分级规则直接采信，未做额外回读。 |

## 四、执行过程摘要（从提问到给出答案）

1. 加载 `datasheet-reader` 技能说明与路由规范（本场景走"参数表/批量结构化指标"工作流）；
2. 环境就绪检查：系统默认 python3 仅 3.6.8（低于要求的 3.10+），按约定选定 `.venv/bin/python`（3.12.16）全程复用；首查 `GET /health/ready` 一次 → healthy（PG/ES 均正常，约 0.03 s）；
3. 上传 PDF → 202 受理，`document_id=doc-ba1f9764100828d27d5375596e01e1d2`（约 0.1 s）；
4. `wait document` 轮询 26 次 / 约 75 s → `ready`（570 chunks）；
5. 读参数抽取规范 parameters.md，确认 6 个 key 均属 `thermal_package` 模板，按"只要部分指标直接传 parameter_keys"规则发起单次合并 `POST /v1/parameter-extractions`（wait=false）→ job `ext-3a7b87e36767409d`；
6. `wait extraction` 轮询 64 次 / 约 189 s → `completed`，返回 7 条 facts（4 参数 found，package_type/package_height not_found，tj_max 双口径 2 条）；
7. 分级核验：package_length/width 两条带严重警告 → `GET /v1/evidence/chunk-eb7dfba4…` 定向回读 p.42 原文核实一致（首次调用因路径携带 `?query` 被客户端路由校验拒绝，改用 `--query` 参数成功）；两个 not_found 项做 1 次 `POST /v1/search:batch`（3 个 query）补查，确认无文本证据（首次因请求体 schema 写成 `document_ids`/字符串 queries 触发 422，对照 api.md 修正为 `document_id` + `{query_id, query, limit}` 对象数组后成功）；
8. 汇总输出结构化表格：4 项 found + 2 项明确标注未找到（含间接证据与图片内数值的说明），全程约 5 分钟，其中文档解析 75 s、参数抽取 189 s 占主要耗时。
