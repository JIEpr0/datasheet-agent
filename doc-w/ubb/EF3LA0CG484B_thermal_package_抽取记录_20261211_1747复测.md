# 器件手册问答测试记录：EF3LA0CG484B 封装尺寸与热阻抽取（17:47 复测，force_refresh）

- 测试时间：2026-12-11 17:47（Asia/Shanghai）
- 服务地址：`DATASHEET_API_BASE_URL=http://127.0.0.1:8001`
- 使用技能：`datasheet-reader`（器件手册解读）
- 解释器：项目 `.venv/bin/python`（系统默认 python3 为 3.6.8 不满足脚本 3.10+ 要求，一次选定全程复用）
- 客户端脚本：`.agents/skills/datasheet-reader/scripts/datasheet_client.py`
- 与 [EF3LA0CG484B_热阻封装参数抽取_测试记录.md](EF3LA0CG484B_热阻封装参数抽取_测试记录.md)（同日 14:25 首测）的差异：本次按用户要求带 `force_refresh: true` 强制重算（不命中缓存），且按现行 SOP 对提示性警告零回读。

---

## 一、本次手册

| 项 | 值 |
|---|---|
| 本地文件 | `runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf`（780 KB） |
| 文档标题 | Anlogic EF3LA0CG484B Thermal Simulation report（热仿真报告） |
| 页数 / 分块 | 6 页 / 40 chunks |
| document_id | `doc-0b99d241ae633bdf8297cba079449ed5` |
| SHA-256 | `0b99d241ae633bdf8297cba079449ed5fe28072a8b97108aba63bcbe3df7ec11` |
| 入库状态 | upload 返回 202 即 `status=ready`、`reused=true`（SHA-256 命中已入库手册，直接复用，无需 wait 轮询） |
| 产物就绪 | markdown / result_package / middle_json / structured_content / images / chunks 全部为 true |

## 二、本次问题

> 本次服务地址为 DATASHEET_API_BASE_URL=http://127.0.0.1:8001
> 请使用器件手册解读技能，上传（如已入库请复用）runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf，
> 等待就绪后调用参数抽取接口，按 parameter_keys: ["package_type", "package_length", "package_width", "package_height", "r_theta_ja", "r_theta_jb", "r_theta_jc"] 且 force_refresh: true 提取封装尺寸与热阻，
> 输出结构化表格并附风速/仿真条件、页码与原文证据。

## 三、回复（结构化抽取结果）

**抽取任务**：`ext-20439cf4770b4b5b`（单次合并提交 7 个 `parameter_keys` 子集，不传整套 profile；`force_refresh=true`，`cached=false`）。10 条 fact 全部 `status=found`、`conflict=false`，无缺项、无冲突；仅带 `evidence_quote_replaced_with_source` 与 `domain_outside_preferred` 提示性警告（后端已回填真实原文），按 SOP 直接采信，未触发任何回读或补查。

### 1. 封装类型与外形尺寸

| 参数 | 原值 | 归一化值 | 适用封装 | 引用（页码 / chunk） | 原文证据 |
|---|---|---|---|---|---|
| package_type 封装类型 | `LFBGA(1919-0.80)0484-SS2` | —（文本） | LFBGA(1919-0.80)0484-SS2 | p.2；`chunk-99c9b487db5e513dbc2254b7` / `chunk-bfcf4afb13008c83c5a7b754` | "Package \| Type: PKG Size \| LFBGA(1919-0.80)0484-SS2: 19×19×1.41 mm" |
| package_length 封装长度 | 19 mm | 19.0 mm | 同上 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 "19×19×1.41 mm" |
| package_width 封装宽度 | 19 mm | 19.0 mm | 同上 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 |
| package_height 封装高度 | 1.41 mm | 1.41 mm | 同上 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 |

### 2. 热阻（按工况分列，禁止跨口径混算）

**Theta-Ja 仿真域**（p.2；`chunk-2be7e98fc6f4db80ba157392`）："The calculation of the LFBGA(1919-0.80)0484-SS2 package's Theta-Ja resistance is in JEDEC Still Air Convection and Forced Convection, the ambient temperature is 85C. Theta-Jb and Theta-Jc resistance in JEDEC Cold Plate domain…"

**RθJA — JEDEC 静风/强迫对流，环境 85 °C，JEDEC 2S2P PCB，die1 功耗 0.78 W**：

| 风速（Flow velocity） | RθJA | 结温 Tj | 板温 TB | 引用（页码 / chunk） | 原文证据 |
|---|---|---|---|---|---|
| 0 LFM（Still Air 静风） | **34.101 °C/W** | 111.599 °C | 92.720 °C | p.4；`chunk-a83c0cd443a615242e6826a2` | "Flow velocity. (LFM): 0 \| Junction Temp.: 111.599 \| Board Temp.: 92.720 \| Ambient Temp.: 85 \| Theta-Ja.: 34.101" |
| 250 LFM（强迫对流） | **30.063 °C/W** | 108.449 °C | 90.198 °C | p.4；`chunk-d743ddcefc53549d55f0324d` | "Flow velocity. (LFM): 250 \| Junction Temp.: 108.449 \| … \| Theta-Ja.: 30.063" |
| 500 LFM | **28.853 °C/W** | 107.505 °C | 89.459 °C | p.4；`chunk-d177a6bd5af00c07845ea548` | "Flow velocity. (LFM): 500 \| Junction Temp.: 107.505 \| … \| Theta-Ja.: 28.853" |
| 750 LFM | **27.969 °C/W** | 106.816 °C | 89.011 °C | p.4；`chunk-f222f905d84d97a32ed692a2` | "Flow velocity. (LFM): 750 \| Junction Temp.: 106.816 \| … \| Theta-Ja.: 27.969" |

**RθJB / RθJC — JEDEC 冷板域，环境 25 °C，JEDEC 2S2P PCB，die1 功耗 0.78 W**（与上表口径不同，分列）：

| 参数 | 数值 | 仿真条件 | 温度细节 | 引用（页码 / chunk） | 原文证据 |
|---|---|---|---|---|---|
| r_theta_jb 结到板 | **24.014 °C/W** | JEDEC Cold Plate；Ta=25 °C | Tj=46.450 °C，TB=27.719 °C | p.5；`chunk-3b5c609b1fa77b9b646bd731` | "Junction Temp.: 46.450 \| Board Temp.: 27.719 \| Ambient Temp.: 25 \| Theta-Jb.: 24.014"（工况定义见 `chunk-498e2ddb9185127060797efd`："…Theta-Jb resistance is in JEDEC Cold Plate domain. The ambient temperature is set at 25C, the PCB board is JEDEC standard 2S2P PCB board, the die1 thermal dissipation power is 0.78W."） |
| r_theta_jc 结到壳（顶面 Top 冷板） | **11.095 °C/W** | JEDEC Cold Plate（Top）；Ta=25 °C | Tj=33.779 °C，Tc=25.125 °C | p.6；`chunk-3ecdc2f42fc71ead83f41309` | "Junction Temp.: 33.779 \| Case Temp.: 25.125 \| Ambient Temp.: 25 \| Theta-Jc.: 11.095"（工况定义见 `chunk-85ac3065f29ad2326a2d5aba`） |

### 3. 校验与口径说明

- **数值自检通过**：(Tj−TB)/P 与表中值吻合——RθJB=(46.450−27.719)/0.78=24.014 ✓、RθJC=(33.779−25.125)/0.78=11.095 ✓、0 LFM RθJA=(111.599−85)/0.78=34.101 ✓。
- **风速趋势**：RθJA 随风速升高单调下降（34.101 → 27.969 °C/W），0 LFM 静风值最保守。
- **口径隔离**：RθJA 为 85 °C 对流口径；RθJB / RθJC 为 25 °C 冷板口径（RθJC 为顶面冷板测试值），不可直接比较或求交集。
- **缺项 / 冲突**：无（7/7 key 全部 found，未触发 `search:batch` 补查）；`package_height_tolerance` 等不在本次请求范围。

---

## 四、从提问到给出答案的执行过程

本次问答从用户提问（17:47:19）到最终答案输出共 8 步，分 4 个阶段（技能加载与环境准备 → 手册入库复用 → 参数抽取 → 分级核验与输出），全程由 `datasheet-reader` 技能约束工作流：

### 步骤 1：受理提问，加载技能

- 调用 skill 工具加载 `datasheet-reader`，取得运行约定与场景路由表；任务命中**"参数表 / 批量结构化指标"**场景：读 `parameters.md` → 单次合并提交 `POST /v1/parameter-extractions`（`wait=false`）→ `wait extraction` → 按分级规则直接出表。

### 步骤 2：前置检查（与步骤 1 同批）

- 确认 PDF 在位：`runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf`（同目录另有 BMR313、CPR61664、LM5145 三份手册未涉及）。
- 确认解释器：系统 `python3` 为 3.6.8（低于 3.10+，弃用），项目 `.venv/bin/python` 在位 → 选定并全程复用，未反复试错。
- 精读 `references/parameters.md`：本次 7 个 key 均为 `thermal_package` 模板子集，故只传 `parameter_keys`，不整套拉取、不前置调 `GET /v1/parameter-profiles`。

### 步骤 3：上传手册——首次因缺环境变量失败，补上后成功

- 第 1 次 upload 未设 `DATASHEET_API_BASE_URL`，客户端报 `configuration: 请设置有效的DATASHEET_API_BASE_URL应用服务根地址`（exit 1）。
- 第 2 次以 `export DATASHEET_API_BASE_URL=http://127.0.0.1:8001` 重试：返回 202，`document_id=doc-0b99d241ae633bdf8297cba079449ed5`，**`status=ready`、`reused=true`**——SHA-256 命中已有入库，直接复用，按约定跳过 `wait document`（0 次轮询）。

### 步骤 4：单次合并提交参数抽取（force_refresh）

```bash
<PY> datasheet_client.py request POST /v1/parameter-extractions \
  --body '{"document_ids":["doc-0b99d241…"],"parameter_keys":["package_type","package_length","package_width","package_height","r_theta_ja","r_theta_jb","r_theta_jc"],"force_refresh":true,"wait":false}'
```

- 返回 202 与 `job_id=ext-20439cf4770b4b5b`（request_fingerprint `969a1bd03ecc0f85`）。

### 步骤 5：轮询等待抽取完成

- `wait extraction ext-20439cf4770b4b5b --timeout 600`；前 60 秒同步轮询后转入后台作业，继续 `job_output` 收取结果。
- 共 71 次轮询 / 约 210 秒后 `status=completed`（17:47:40 提交 → 17:51:10 完成）。
- 返回 **10 条 fact**：封装 4 项各 1 条；RθJA 因手册给出 4 个风速工况（0/250/500/750 LFM）拆为 4 条，每条自带 `conditions.airflow/power/board_type/ambient_temperature`；RθJB、RθJC 各 1 条。`force_refresh=true` 下 `cached=false`，为强制重算结果。

### 步骤 6：分级核验（零额外调用）

- 全部 10 条 `status=found`、`conflict=false`；出现的警告仅为提示级——`evidence_quote_replaced_with_source`（后端已回填真实原文）与 `domain_outside_preferred`（报告章节域标签为 other），按现行 SOP **均不触发回读**。
- 无 `value_not_verbatim_in_cited_chunk` / `ordering_violation`，无 `not_found` / `ambiguous` → 未调用 `GET /v1/evidence`、`search:batch`、`outline`、`sections:read`（0 次）。

### 步骤 7：整理并输出结构化答案

- 直接基于返回的 `raw_values` / `normalized_values` / `conditions` / `evidence[].page/section_title/quote` 生成答案：封装类型与尺寸表、分工况热阻表（风速/环境温度/结温板温壳温/板型/功耗）、每条附页码 + chunk 引用 + 原文摘录。
- 附加一致性自检（功耗除算复核各热阻值）与口径隔离说明；按技能约定未落盘 `.runs/` 审计文件，后续应用户要求才整理为本记录。

### 全程调用开销小结

| 接口 / 动作 | 次数 | 耗时 | 说明 |
|---|---|---|---|
| skill 加载 + 文件/解释器检查 + 读 parameters.md | 1 批 | 秒级 | 阶段 0 前置 |
| POST /v1/documents（upload） | 2 | 第 1 次失败 / 第 2 次 0.018 s | 首次缺 BASE_URL 报 configuration，补齐后 202 即 ready |
| wait document（解析轮询） | 0 | — | 已入库复用（reused=true，status=ready） |
| POST /v1/parameter-extractions | 1 | 0.01 s | 合并提交 7 keys + force_refresh |
| GET /v1/parameter-extractions/{id}（wait 轮询） | 71 | 约 210 s | 抽取完成，10 条 fact |
| GET /v1/evidence / search:batch / outline / sections:read | 0 | — | 无严重警告、无缺项，按 SOP 零回读 |
