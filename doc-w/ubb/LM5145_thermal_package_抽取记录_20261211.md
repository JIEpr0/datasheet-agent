# LM5145 热特性与封装外形参数抽取记录

- **时间**：2026-12-11（Asia/Shanghai）
- **服务**：datasheet-agent REST API（DATASHEET_API_BASE_URL=http://127.0.0.1:8001）
- **技能**：datasheet-reader（器件手册解读），profile_id = `thermal_package`

## 一、手册信息

| 项目 | 值 |
|---|---|
| 原始文件 | `runtime/ubb-case/LM5145RGYR_ti_lm5145.pdf`（TI，71 页，SHA-256 `9916caab…`） |
| document_id | `doc-9916caabb1429cc97985e260e0d0b0cc`（本次实际入库，非复用） |
| 解析产物 | markdown/chunks 等 6 类齐备，chunk_count = 820 |
| 抽取任务 | `ext-393138f7ed324b4b`（POST /v1/parameter-extractions，wait=false，异步轮询约 297 s 完成） |
| 适用型号 | LM5145（RGY 封装代号：LM5145RGYR / LM5145RGYT，20-pin VQFN） |

## 二、提问

> 本次服务地址为 DATASHEET_API_BASE_URL=http://127.0.0.1:8001
> 请使用器件手册解读技能，上传（如已入库请复用）runtime/ubb-case/LM5145RGYR_ti_lm5145.pdf，
> 等待就绪后调用参数抽取接口，按 profile_id: "thermal_package" 提取全部 12 项热特性与封装外形参数，
> 输出结构化表格并附测试条件、页码与原文证据。

## 三、回复（12 项参数抽取结果）

### 主表

| # | 参数 | 原值（Min / Typ / Max / Nominal） | 归一化值 | 测试条件 / 口径 | 引用 | 原文摘录 |
|---|------|--------------------------------|---------|----------------|------|---------|
| 1 | 封装类型 `package_type` | — / — / — / **VQFN**（RGY 封装图代号，20 引脚，带可润湿侧缘 wettable flanks；机械图称 PLASTIC QUAD FLATPACK – NO LEAD） | VQFN (RGY), 20 pins | Device Information 表；Tape & Reel 表（*All dimensions are nominal） | [LM5145RGYR_ti_lm5145.pdf p.1; chunk-5d7354b192ccaa0c62c34dba] [p.67; chunk-c00a1dca1572d0f3a08fb310] [p.64; chunk-ca70ef4237a3f25f1c45e545] [p.69; chunk-d1003787c410e7bec0954246] | "PART NUMBER: LM5145 \| PACKAGE(1): VQFN (20) \| BODY SIZE (NOM): 4.50 mm × 3.50 mm"；"Device: LM5145RGYR \| Package Type: VQFN \| Package Drawing: RGY \| Pins: 20" |
| 2 | 封装长度 `package_length` | — / — / — / **4.50 mm**（BODY SIZE NOM，X 向） | 4.5 mm | Device Information 表（标称体尺寸；机械图纸 D 尺寸区间 4.4–4.6 mm 见 p.63 图） | [LM5145RGYR_ti_lm5145.pdf p.1; chunk-5d7354b192ccaa0c62c34dba] | "BODY SIZE (NOM): 4.50 mm × 3.50 mm" |
| 3 | 封装宽度 `package_width` | — / — / — / **3.50 mm**（BODY SIZE NOM，Y 向） | 3.5 mm | 同上（图纸 E 尺寸区间 3.4–3.6 mm 见 p.63 图） | [LM5145RGYR_ti_lm5145.pdf p.1; chunk-5d7354b192ccaa0c62c34dba] | "BODY SIZE (NOM): 4.50 mm × 3.50 mm" |
| 4 | 封装高度 `package_height` | — / — / **1 mm**（max）/ — | 1.0 mm (max) | 第 13 章机械图（RGY 封装图标题） | [LM5145RGYR_ti_lm5145.pdf p.63–64; chunk-1da7521ff017d1080dff7123, chunk-ca70ef4237a3f25f1c45e545] | "VQFN - 1 mm max height"（机械图标题） |
| 5 | 封装高度公差 `package_height_tolerance` | 未提供 | — | 图纸 A 尺寸公差数值位于封装图图片中，解析文本无逐字数值 | （经 search:batch 补查，无文本证据） | — |
| 6 | 工作温度 `operating_temperature` | **−40 / — / 125 °C**（T_J） | −40 ~ 125 ℃ | 推荐工作结温（Recommended Operating Conditions） | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-105407b180f5876a86031701] | "T_J \| Operating junction temperature \| MIN: −40 \| MAX: 125 \| UNIT: °C"（订购表 p.67 亦标注 "Op temp (°C): −40 to 125"） |
| 7 | 最高壳温 `tc_max` | 手册未提供 | — | §7.1 绝对最大额定表中仅列 T_J 与 T_stg，无壳温 TC 额定 | [LM5145RGYR_ti_lm5145.pdf p.6; chunk-441d0239190f16bd62188f77, chunk-031084b4433fe4d5379a6264] | 该表仅含 "Operating junction temperature, T_J … MAX: 150" 与 "Storage temperature, T_stg −55~150 °C" |
| 8 | 最高结温 `tj_max` | — / — / **150 °C**（绝对最大额定）；推荐工作口径见第 6 行 125 °C | 150 ℃ (abs max) | §7.1 Absolute Maximum Ratings（应力额定，非功能条件） | [LM5145RGYR_ti_lm5145.pdf p.6; chunk-441d0239190f16bd62188f77] | "Operating junction temperature, T_J \| MAX: 150 \| UNIT: °C" |
| 9 | 结到顶部热特征参数 `r_theta_jt` | — / **0.4 °C/W** / — | 0.4 ℃/W | ψJT，Table 7.4 Thermal Information，RGY (VQFN) 20 pins | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-fc9b14a3075bb0d75cee0ae4] | "ψJT \| Junction-to-top characterization parameter \| LM5145: 0.4 \| UNIT: °C/W" |
| 10a | 结到壳热阻（顶） `r_theta_jc` | — / **28.0 °C/W** / — | 28.0 ℃/W | RθJC(top)，Table 7.4，RGY (VQFN) 20 pins | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-5bb495228f9fce8350c34c05] | "RθJC(top) \| Junction-to-case (top) thermal resistance \| LM5145: 28" |
| 10b | 结到壳热阻（底） `r_theta_jc` | — / **2.1 °C/W** / — | 2.1 ℃/W | RθJC(bot)，Table 7.4，RGY (VQFN) 20 pins（EP 散热焊盘方向） | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-305f4a0a55365e0e568f370c] | "RθJC(bot) \| Junction-to-case (bottom) thermal resistance \| LM5145: 2.1" |
| 11 | 结到板热阻 `r_theta_jb` | — / **11.8 °C/W** / — | 11.8 ℃/W | RθJB，Table 7.4，RGY (VQFN) 20 pins | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-b5bc6afba0c015bc49ef24f9] | "RθJB \| Junction-to-board thermal resistance \| LM5145: 11.8" |
| 12 | 结到环境热阻 `r_theta_ja` | — / **36.8 °C/W** / — | 36.8 ℃/W | RθJA，Table 7.4，RGY (VQFN) 20 pins（板层/风速等 JEDEC 明细本册证据未给出） | [LM5145RGYR_ti_lm5145.pdf p.7; chunk-184be041fb7fe8160ce2a3ef] | "RθJA \| Junction-to-ambient thermal resistance \| LM5145: 36.8 \| UNIT: °C/W" |

### 测试条件与口径说明（表 7.4 共用）

- 热阻/热特征参数均为 **Typ 值**，封装列 = **RGY (VQFN), 20 PINS**，出自 §7.4 Thermal Information 表（p.7）；脚注(1)：详细传统/新型热指标定义见 TI《Semiconductor and IC Package Thermal Metrics》应用报告（spra953）。
- **口径隔离**：T_J 150 °C 为 §7.1 绝对最大额定（应力额定），−40~125 °C 为 §7.3 推荐工作范围（可正常工作区间），两者分列、不可混用。
- RθJA/RθJB 的 JEDEC 板层（如 2s2p/1s0p）与风速条件在本册已解析文本中未逐字给出，如需 JEDEC 精确工况需查 TI 热计算工具或应用报告。

### 缺失项与冲突核验说明

| 项目 | 说明 |
|---|---|
| 未找到（手册确实未提供） | `tc_max`（壳温额定）：§7.1 仅列 T_J、T_stg；`package_height_tolerance`：高度公差数值嵌于 p.63 封装图图片内，解析文本无逐字数值。均按规则不做编造、不补 0。 |
| 已补查回填 | `package_length/width`（抽取任务初判 not_found）经 1 次 `search:batch` 补查，在 p.1 Device Information 表获得逐字证据 "BODY SIZE (NOM): 4.50 mm × 3.50 mm"；`package_height` 在 p.63–64 机械图标题获得 "VQFN - 1 mm max height"。 |
| conflict=true（已定向回读核实，非实质冲突） | `package_type` 的多条记录实为同一封装的不同表述（VQFN (20) / VQFN (RGY) / PLASTIC QUAD FLATPACK – NO LEAD / RGY 20-Pin VQFN With Wettable Flanks），5 条证据逐字核实一致。唯一异常：Fact "RGY Package 20-Pin VQFN With Wettable Flanks" 的引用锚点 `chunk-402e8edcd3ab66aea8ff9439`（p.5，EP 引脚行）不含该字符串（`value_not_verbatim_in_cited_chunk` 属实）；该标题实际出自 p.4 Figure 6-1，数值/表述与其余 4 条证据一致，采信。 |
| 严重警告（已定向回读核实） | `package_type`(VQFN (20))、`package_type`(VQFN (RGY))、`r_theta_ja`(36.8) 三条带 `evidence_quote_replaced_with_source`，回读 p.1/p.67/p.7 原文均为逐字匹配，采信。 |

## 四、执行过程摘要

1. 上传 PDF → 202 受理，`document_id=doc-9916caabb1429cc97985e260e0d0b0cc`；
2. `wait document` 轮询 42 次 / 123 s → `ready`（820 chunks）；
3. 单次合并 `POST /v1/parameter-extractions`（profile_id=thermal_package，wait=false）→ job `ext-393138f7ed324b4b`；
4. `wait extraction` 轮询 100 次 / 297 s → `completed`，返回 20 条 facts；
5. 分级核验：5 条异常 facts（conflict 或严重警告）逐条 `GET /v1/evidence/{chunk_id}` 回读原文核实；5 个 not_found 参数做 1 次 `POST /v1/search:batch` 补查后回填 3 项（长/宽/高），其余 2 项确认手册未提供。
