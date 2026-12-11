# 参数抽取标准操作规范（SOP）与速查表

参数抽取仅需两个核心接口：`POST /v1/parameter-extractions`（异步提交 `wait: false`）与 `GET /v1/parameter-extractions/{job_id}`（`wait extraction` 轮询）。

## 一、标准 4 步流程

1. **文档就绪**：复用已有 `document_id`，或直接 `upload` + `wait document` 至 `ready`（同 SHA-256 自动复用）。
2. **单次合并提交**：对照下方速查表选定 `profile_id` / `parameter_keys` / `parameter_names`，**同一手册合并为 1 次 POST**（后端按 key 自动去重；仅当多册需不同 `target_mpn` 时分册提交），避免重复抽同一份手册，也无需每次前置调 `GET /v1/parameter-profiles`：
   ```bash
   <PY> "<SKILL_DIR>/scripts/datasheet_client.py" request POST /v1/parameter-extractions \
     --body '{"document_ids":["doc-xxx"],"profile_id":"thermal_package","wait":false}'
   <PY> "<SKILL_DIR>/scripts/datasheet_client.py" wait extraction "<job_id>" --timeout 600
   ```
   超时返回 `timeout_waiting` 时继续轮询原 `<job_id>`，不重提 POST。
3. **分级核验（核心：省时提效）**：
   - **直接采信（0 次额外调用）**：`status == "found"`、`conflict == false`、且不含数值/顺序异常警告（`value_not_verbatim_in_cited_chunk`、`ordering_violation`）时，直接基于返回里的 `raw_values`、`normalized_values`、`conditions` 与 `evidence`（已含 `chunk_id`、`page`、`section_title`、`quote`）作答；`evidence_quote_replaced_with_source` 与 `domain_outside_preferred` 仅为提示信息（后端已回填真实原文），**不要触发回读**，也**不要为了复核正常条目而调用 `GET outline`、`sections:read` 或逐条 `GET /v1/evidence`**。
   - **定向复核（仅针对异常项，查询参数必须用 `--query`，禁止拼 `?` 到路径）**：
     - 某条出现 `conflict == true`、`value_not_verbatim_in_cited_chunk` 或 `ordering_violation` → 仅对该条 `chunk_id` 回读一次：
       ```bash
       <PY> "<SKILL_DIR>/scripts/datasheet_client.py" request GET /v1/evidence/<chunk_id> \
         --query expected_document_id=<doc_id>
       ```
     - 某参数为 `not_found` / `ambiguous` → 仅对缺项做 1 次 `POST /v1/search:batch` 补查（注意单数 `document_id` 与对象数组 `queries`），仍无证据则标未找到，不编造数值：
       ```bash
       <PY> "<SKILL_DIR>/scripts/datasheet_client.py" request POST /v1/search:batch \
         --body '{"document_id":"doc-xxx","queries":[{"query_id":"q1","query":"package height dimensions","limit":6}],"mode":"hybrid","rerank":true}'
       ```
4. **输出结果**：输出结构化表格（参数、原值 Min/Typ/Max/Nominal 与单位、归一化值、工况/型号/封装、引用 `[文件名 p.N; chunk-ID]` 与简短原文摘录），并单列缺项/冲突说明。常规抽取默认不写 `.runs/` 文件，用户明确要求留档时再加 `--output`。

## 二、内置 7 套模板与 40 个标准 `parameter_keys` 速查表

| `profile_id` | 适用场景 | 包含的标准 `parameter_keys` |
|---|---|---|
| `ldo` | LDO 稳压器（9 项） | `supply_voltage_operating`, `vin_abs_max`, `output_voltage`, `dropout_voltage`, `quiescent_current`, `output_current_max`, `min_output_capacitor`, `min_input_capacitor`, `operating_temperature` |
| `mosfet` | MOSFET（7 项） | `vds_max`, `vgs_max`, `vgs_th`, `rds_on`, `id_continuous`, `qg_total`, `operating_temperature` |
| `logic_interface` | 逻辑/接口芯片（9 项） | `supply_voltage_operating`, `vin_abs_max`, `voh`, `vol`, `vih`, `vil`, `quiescent_current`, `propagation_delay`, `operating_temperature` |
| `crystal` | 晶振（7 项） | `nominal_frequency`, `load_capacitance`, `esr_max`, `shunt_capacitance`, `crystal_type`, `oscillation_mode`, `operating_temperature` |
| `fuse` | 保险丝（4 项） | `rated_current`, `rated_voltage`, `body_material`, `operating_temperature` |
| `generic_ic` | 通用 IC（8 项） | `supply_voltage_operating`, `vin_abs_max`, `quiescent_current`, `voh`, `vol`, `vih`, `vil`, `operating_temperature` |
| `thermal_package` | 热特性与封装外形（12 项） | `package_type`, `package_length`, `package_width`, `package_height`, `package_height_tolerance`, `operating_temperature`, `tc_max`, `tj_max`, `r_theta_jt`, `r_theta_jc`, `r_theta_jb`, `r_theta_ja` |

### 入参选用规则
- **选整套指标**：传 `profile_id`；若只需某套模板里的部分指标，直接传 `parameter_keys`（不要整套拉完再丢弃）。
- **模板外的新指标 / 中文或符号**：传 `parameter_names`（如 `["关断电流 (ISD)", "ESD HBM"]`），后端先匹配内置别名，未命中按自由参数抽取；同一请求可与 `profile_id` / `parameter_keys` 混传。
- **严禁凭空猜测未在上表列出的 `parameter_keys`**；需完整字段描述时再查 `GET /v1/parameter-profiles`。
- **多型号手册**：按需传 `target_mpn`；多册对应不同型号时分别提交，避免用单册型号误过滤另一册。

## 三、对齐口径与缓存边界

- **数值与表达式**：保留 `raw_values` 原列属性（空列不从邻列复制）；`normalized_values` 已统一标准单位（电压 `V`、电流 `A`、电阻 `Ohm`、电容 `F`、热阻 `C/W`、长度 `mm`、温度 `C`）；当数值为 `null` 但 `expression_*` 非空（如 `VCC - 0.1`、`0.3 * VDD`）时表示相对表达式，不可当固定常数直接相减。
- **工况与域隔离**：推荐工作范围与绝对最大额定、不同温度/负载/供电/封装/top-bottom 条件必须分列比较，不混算交集；`applicable_mpn`、`package`、`footnotes` 决定适用性。
- **缓存规则**：同文档产物/Schema/抽取器版本的内置标准规格自动共享持久化缓存；`target_mpn` 与自由自定义规格按请求执行不串用缓存。`force_refresh` 默认保持 `false`。
- **可选接口**：`GET /v1/documents/{id}/parameters` 用于读取缓存；`POST /v1/parameters:compare` 为可选确定性对比（已抽完时可传 `auto_extract: false`），常规多手册报告由 Skill 直接按 `facts` 对齐生成即可。
