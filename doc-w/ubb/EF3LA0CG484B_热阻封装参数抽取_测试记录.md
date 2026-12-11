# 器件手册问答测试记录：EF3LA0CG484B 封装尺寸与热阻抽取

- 测试时间：2026-12-11（Asia/Shanghai）
- 服务地址：`DATASHEET_API_BASE_URL=http://127.0.0.1:8001`
- 使用技能：`datasheet-reader`（器件手册解读）
- 解释器：`~/miniconda3/bin/python`（3.14.10，系统默认 python3 为 3.6.8 不满足脚本要求）
- 客户端脚本：`.agents/skills/datasheet-reader/scripts/datasheet_client.py`

---

## 一、本次手册

| 项 | 值 |
|---|---|
| 本地文件 | `runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf` |
| 文档标题 | Anlogic EF3LA0CG484B Thermal Simulation report（热仿真报告，日期 2023.07.06） |
| 页数 / 分块 | 6 页 / 40 chunks |
| document_id | `doc-0b99d241ae633bdf8297cba079449ed5` |
| SHA-256 | `0b99d241ae633bdf8297cba079449ed5fe28072a8b97108aba63bcbe3df7ec11` |
| 入库状态 | upload 受理（202）→ wait 就绪（ready），MinerU 解析完成，非复用缓存（`reused: false`） |

## 二、本次问题

> 本次服务地址为 DATASHEET_API_BASE_URL=http://127.0.0.1:8001。请使用器件手册解读技能，上传（如已入库请复用）runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf，等待就绪后调用参数抽取接口，按 parameter_keys: ["package_type", "package_length", "package_width", "package_height", "r_theta_ja", "r_theta_jb", "r_theta_jc"] 提取封装尺寸与热阻，输出结构化表格并附风速/仿真条件、页码与原文证据。

## 三、回复（结构化抽取结果）

**抽取任务**：`ext-c80efb1c82a3458a`（单次合并提交，7 个 parameter_keys 全部 `found`，无冲突、无缺项）

### 1. 封装类型与外形尺寸

| 参数 | 原值 | 归一化值 | 适用型号 / 封装 | 引用 | 原文证据 |
|---|---|---|---|---|---|
| 封装类型 package_type | `LFBGA(1919-0.80)0484-SS2` | —（文本） | EF3LA0CG484B / 同左 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | "Package \| Type: PKG Size \| LFBGA(1919-0.80)0484-SS2: 19×19×1.41 mm" |
| 封装长度 package_length | 19 mm | 19.0 mm | EF3LA0CG484B / LFBGA(1919-0.80)0484-SS2 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 "19×19×1.41 mm" |
| 封装宽度 package_width | 19 mm | 19.0 mm | 同上 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 |
| 封装高度 package_height | 1.41 mm | 1.41 mm | 同上 | p.2；`chunk-bfcf4afb13008c83c5a7b754` | 同上 |

### 2. 热阻（分工况，禁止跨工况混算）

**Theta-Ja 仿真条件**（p.2 原文）："The calculation of the LFBGA(1919-0.80)0484-SS2 package's Theta-Ja resistance is in JEDEC Still Air Convection and Forced Convection, the ambient temperature is 85C. Theta-Jb and Theta-Jc resistance in JEDEC Cold Plate domain…"，PCB 为 JEDEC standard 2S2P，die1 功耗 0.78 W。

| 参数 | 风速（Flow velocity） | 环境温度 | Theta 值 | 仿真结温/板温/壳温 | 引用 | 原文证据 |
|---|---|---|---|---|---|---|
| Θ-Ja r_theta_ja | 0 LFM（Still Air 静风） | 85 °C | **34.101 °C/W** | 结 111.599 °C / 板 92.720 °C | p.4；`chunk-a83c0cd443a615242e6826a2` | "Flow velocity. (LFM): 0 \| Junction Temp.: 111.599 \| Board Temp.: 92.720 \| Ambient Temp.: 85 \| Theta-Ja. (°C/W): 34.101" |
| Θ-Ja r_theta_ja | 250 LFM（强迫对流） | 85 °C | **30.063 °C/W** | 结 108.449 °C / 板 90.198 °C | p.4；`chunk-d743ddcefc53549d55f0324d` | "Flow velocity: 250 \| Junction Temp.: 108.449 \| Board Temp.: 90.198 \| Ambient Temp.: 85 \| Theta-Ja.: 30.063" |
| Θ-Ja r_theta_ja | 500 LFM（强迫对流） | 85 °C | **28.853 °C/W** | 结 107.505 °C / 板 89.459 °C | p.4；`chunk-d177a6bd5af00c07845ea548` | "Flow velocity: 500 \| Junction Temp.: 107.505 \| Board Temp.: 89.459 \| Ambient Temp.: 85 \| Theta-Ja.: 28.853" |
| Θ-Ja r_theta_ja | 750 LFM（强迫对流） | 85 °C | **27.969 °C/W** | 结 106.816 °C / 板 89.011 °C | p.4；`chunk-f222f905d84d97a32ed692a2` | "Flow velocity: 750 \| Junction Temp.: 106.816 \| Board Temp.: 89.011 \| Ambient Temp.: 85 \| Theta-Ja.: 27.969" |
| Θ-Jb r_theta_jb | JEDEC Cold Plate（冷板法，非风冷口径） | 25 °C | **24.014 °C/W** | 结 46.450 °C / 板 27.719 °C | p.5；`chunk-3b5c609b1fa77b9b646bd731` | "Junction Temp.: 46.450 \| Board Temp.: 27.719 \| Ambient Temp.: 25 \| Theta-Jb. (°C/W): 24.014"（2S2P 板，die1 0.78 W） |
| Θ-Jc r_theta_jc | JEDEC Cold Plate，顶面（Top）冷板 | 25 °C | **11.095 °C/W** | 结 33.779 °C / 壳 25.125 °C | p.6；`chunk-3ecdc2f42fc71ead83f41309` | "Junction Temp.: 33.779 \| Case Temp.: 25.125 \| Ambient Temp.: 25 \| Theta-Jc. (°C/W): 11.095"（"(Top Cold plate test)"） |

### 3. 核验与口径说明

- **核验结论**：全部 9 条 fact 均 `status=found`、`conflict=false`；`package_type` 与全部热阻条目曾带 `evidence_quote_replaced_with_source` 警告，已对 7 个 chunk 逐一调 `GET /v1/evidence` 回读原文，所有数值逐字命中，可直接采信。
- **风速趋势**：Θ-Ja 随风速升高单调下降（34.101 → 27.969 °C/W），0 LFM 静风值最保守。
- **口径隔离**：Θ-Ja 为 JEDEC 自然/强迫对流 + 85 °C 环境；Θ-Jb、Θ-Jc 为 JEDEC 冷板域 + 25 °C 环境，两者不可直接比较或求交集；Θ-Jc 为顶面冷板测试值。
- **无缺项**：7 个参数均未出现 `not_found`/`ambiguous`，无需补查；文中未给封装高度公差等额外项（不在本次请求 key 内）。

---

## 四、从提问到给出答案的完整执行过程

本次问答从用户提问开始到最终答案输出，共 8 个步骤，可分为 4 个阶段（环境准备 → 手册入库 → 参数抽取 → 核验与输出），全程由 `datasheet-reader` 技能约束工作流：

### 步骤 1：受理提问，加载技能（阶段 0）

- 用户给出服务地址、手册路径、7 个 `parameter_keys` 与输出要求（结构化表格 + 风速/仿真条件 + 页码 + 原文证据）。
- 调用 skill 工具加载 `datasheet-reader`，读取运行约定与场景路由表；本任务命中**"参数表 / 批量结构化指标"**场景，对应标准工作流：读 `parameters.md` → 单次合并提交 `POST /v1/parameter-extractions`（`wait=false`）→ `wait extraction` → 按分级规则直接出表。

### 步骤 2：任务前置检查（阶段 0，与步骤 1 同批并行）

- 确认 PDF 在位：`runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf`（780 KB；同目录另有 BMR313、CPR61664、LM5145 三份手册未涉及本次任务）。
- 确认技能资源在位：`scripts/datasheet_client.py` 与 `references/`（api.md / parameters.md / openapi.json / workflows.md）。
- 精读 `references/parameters.md`：掌握标准 4 步流程、7 套内置模板与 40 个标准 key 速查表、分级核验（禁止全量回读）规则、缓存边界。本次所需 7 个 key 均为 `thermal_package` 模板的子集，故只传 `parameter_keys`，不整套拉取、不前置调 `GET /v1/parameter-profiles`。

### 步骤 3：选定 Python 解释器（阶段 0，一次选定全程复用）

| 尝试 | 结果 | 处置 |
|---|---|---|
| 系统 `python3` | 3.6.8，低于脚本要求的 3.10+ | 弃用 |
| `uv run python` | 报错 `Could not acquire lock`（无法创建临时文件） | 弃用 |
| conda 安装 | `~/miniconda3/bin/python` = 3.14.10 ✔ | 选定，本会话全程复用，未反复试错 |

### 步骤 4：手册上传入库（阶段 1）

```bash
DATASHEET_API_BASE_URL=http://127.0.0.1:8001 <PY> datasheet_client.py upload \
  runtime/ubb-case/EF3LA0CG484B_Anlogic_thermal_report.pdf
```

- 返回 202 受理：`document_id=doc-0b99d241ae633bdf8297cba079449ed5`，`status=uploaded`、`reused=false`（按技能约定直接 upload，后端按 SHA-256 自动去重，无需先查库）。

### 步骤 5：等待解析就绪（阶段 1）

```bash
<PY> datasheet_client.py wait document doc-0b99d241ae63… --timeout 600
```

- 轮询 5 次 / 约 12 秒后 `status=ready`：MinerU 解析完成（`remote_status=completed`），markdown/result_package/middle_json/structured_content/images/chunks 全部就绪，`chunk_count=40`。

### 步骤 6：提交并等待参数抽取（阶段 2）

```bash
<PY> datasheet_client.py request POST /v1/parameter-extractions \
  --body '{"document_ids":["doc-0b99d241…"],"parameter_keys":["package_type","package_length","package_width","package_height","r_theta_ja","r_theta_jb","r_theta_jc"],"wait":false}'
<PY> datasheet_client.py wait extraction ext-c80efb1c82a3458a --timeout 600
```

- 异步提交返回 202 与 `job_id=ext-c80efb1c82a3458a`；轮询 74 次 / 约 219 秒后 `status=completed`。
- 返回 9 条 fact：封装 4 项各 1 条；Θ-Ja 因手册给出 4 个风速工况（0/250/500/750 LFM）拆为 4 条记录，每条自带 `conditions.airflow`；Θ-Jb、Θ-Jc 各 1 条。全部 `found` 且 `conflict=false`。

### 步骤 7：分级核验（阶段 3，仅针对异常条目）

- **直接采信组（0 次额外调用）**：package_length / width / height 三条仅带 `domain_outside_preferred` 提示性警告，不属严重警告，直接采信，不回读。
- **定向复核组（7 次回读）**：`package_type` 与 6 条热阻 fact 带严重警告 `evidence_quote_replaced_with_source`，按规则对涉及的 7 个 chunk_id 各调一次 `GET /v1/evidence/{chunk_id}?expected_document_id=<id>`。
- **核验结果**：34.101 / 30.063 / 28.853 / 27.969 / 24.014 / 11.095 及 `LFBGA(1919-0.80)0484-SS2: 19×19×1.41 mm` 在对应 chunk 原文中逐字命中，警告仅为引文格式问题，数值可信，无冲突、无缺项，未触发 `search:batch` 补查。

> **执行小插曲**：首次回读时把 query string 直接拼进路径（`GET /v1/evidence/chunk-xxx?expected_document_id=…`），被客户端脚本路由白名单拒绝（`invalid_route`）。查看脚本源码确认 `request` 子命令须用可重复的 `--query key=value` 传查询串，改正后 7 个 chunk 一次全部回读成功。

### 步骤 8：整理并输出结构化答案（阶段 3）

- 按 SOP 直接基于返回的 `raw_values` / `normalized_values` / `conditions` / `evidence[].page/section_title/quote` 生成答案，**未调用** `GET outline`、`sections:read`，也未逐条重复回读正常条目。
- 输出内容：封装类型与尺寸表、分工况热阻表（含风速/环境温度/仿真结温板温壳温）、每条的页码 + chunk 引用 + 原文摘录，表后单列核验结论与口径隔离说明（Θ-Ja 为 85 °C 对流口径，Θ-Jb/Θ-Jc 为 25 °C 冷板口径，不混算）。
- 按技能约定未落盘 `.runs/` 审计文件；后续应用户要求才将全过程整理为本记录文件。

### 全程调用开销小结

| 接口 / 动作 | 次数 | 耗时 | 说明 |
|---|---|---|---|
| skill 加载 + 文件检查 + 读 parameters.md | 1 批 | 秒级 | 阶段 0 前置 |
| 解释器探测 | 3 次 | 秒级 | 仅选定一次 |
| POST /v1/documents（upload） | 1 | 0.04 s | 202 受理 |
| GET /v1/documents/{id}（wait 轮询） | 5 | 12 s | 解析就绪 |
| POST /v1/parameter-extractions | 1 | 0.01 s | 合并提交 7 keys |
| GET /v1/parameter-extractions/{id}（wait 轮询） | 74 | 约 219 s | 抽取完成，9 条 fact |
| GET /v1/evidence/{chunk_id} | 7 | 秒级 | 仅核验被严重警告标记的 chunk |
| 补查 search:batch / outline / sections:read | 0 | — | 无缺项、无冲突，未触发 |
