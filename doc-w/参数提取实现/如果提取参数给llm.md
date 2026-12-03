拿到了完整实测数据（6 批 / 134 块），三个问题逐一回答：

## 1. 章节筛选保留的是整表还是精选行？——**整表进候选，不预筛行**

从实测看得很清楚（batch3：31 块全是 `table_row`）：程序通过 `read_sections` 把入选章节的**所有表格行整表搬进候选**，不做“这行有没有用”的判断——因为**行级价值判断正是留给 LLM 的活**，程序一旦在这里精选（比如按关键词筛“含 VDO 的行”），就会重蹈 VO⊂VOH 的覆辙（条件、脚注、相邻行的关联会被切断）。   --或者考虑一下选取大致行和相邻几行的完整内容并保留表头，题注等信息

真正的“行筛选”发生在**章节层面**：

- 章节粒度先筛：只读 `allowed_domains` 命中的章节（电特性表、推荐工况、引脚表……），应用叙事章节默认不进（`element_types` 只在 pin/application 域放宽到 text）；
- 参数域过滤兜底：分批时每个批次只带“在这个域里合法”的参数（batch1 引脚域只带 `min_output_capacitor`，不带 `dropout_voltage`——压差不该出现在引脚表里）；
- 还有总量护栏：章节选择上限 `max_sections_per_traversal=40`。

所以准确说法是：**选择相关的整表进候选池，域过滤决定哪些表进，行级选择交给 LLM**。



**过程举例：**

```
MinerU 解析完：全册 27 张表，每张表已拆成行块（每行带 heading_path、表名、列头、脚注）

第一步  域过滤（筛表）：
   27 张表 → 每张表按其表名/章节分类出域 → 与 3 个参数的 allowed_domains 匹配
   → 7 张表的行进入候选池（134 行）：
        6.6/6.7 电特性表(8400A/8401A) 27+27 行   ← 压差、供电电压的家
        6.5 电特性 General 17 行
        推荐工况表 15 行                          ← 供电电压、输出电容的家
        引脚表(续) 4 行 / 封装引出 13 行          ← 输出电容的应用域旁证
        Design Parameters 7 行
   → 其余 20 张表整表出局（域匹配）
   (还有检索补盲，或者兜底都在第一部完成，之后会合并去重)

第二步  域分桶：134 行按域标签分成 4 堆（electrical / recommended / pin / application）

第三步  桶内装箱：每堆按 12000 字符装箱 → 4 堆装成 6 箱（电特性堆 19623 字符拆 3 箱）

第四步  逐箱送 LLM：每箱一次调用，箱内参数清单按域裁剪
        （引脚箱只问 min_output_capacitor；电特性箱问全部 3 个参数）
```

==流程解释==：

整个参数抽取过程的流程大致是：候选定位-分域llm结构化抽取-多级校验-持久化与多手册聚合对比

其中候选定位是决定给llm什么范围的内容的，一次调用的流程大概分为四步：

​	PathA 章节遍历（上面说的按照正则域筛选章节）
​	PathB 检索补盲（补充正文或者其他没找到的内容）
​	Fallback兜底（前面两路全空后触发读取前12节）
​	前面是集中得到全部候选内容块的方法。之后进入域分桶，相当于分为不同主题的区域，待抽取的参数会对应到自己区域，llm回去这些区域抽取这些参数。但是桶可能会超出上下文，所以llm执行的单位是箱。对桶内进行装箱。但是每箱如果都会携带表格的完整信息（表头，脚注）。每个块也有自己的信息。最终有几箱就调几次llm，让llm抽取对应的参数。  比如有4个桶，可能前3个桶比较小，3个箱子，而第4个桶比较大，2个箱，那一共就是4个桶，5个箱子，调5个批次llm。

```
箱携带信息：
--- [domain=... | section=... | page=6] ---        ← 箱级注入：换表分隔条
表名: 6.5 Electrical Characteristics: General       ← 箱级注入：表头行（每表一次）
表头: PARAMETER | TEST CONDITIONS | MIN | TYP | MAX | UNIT
[chunk-ec06... | p6 | ...] PARAMETER: V_UVLO1(IN) | ...   ← 块1（自己就带表名列头，但注入统一格式）
  [脚注] (1) ...
[chunk-next | p6 | ...] PARAMETER: V_HYS1(IN) | ...       ← 块2（同表，紧随其后）

块携带信息：
chunk_id        chunk-ec06484f...          ← 自己的 ID
page            6                          ← 自己在哪页
section_id      sec-13b1c6d7...            ← 所属章节 ID
section_title   TPS7A84A... > 6.5 Electrical Characteristics: General  ← 完整标题路径
section_domain  ELECTRICAL_CHARACTERISTICS ← 域标签
table_title     6.5 Electrical Characteristics: General   ← 所属表名
column_headers  (PARAMETER, PARAMETER, TEST CONDITIONS, MIN, TYP, MAX, UNIT)  ← 所属表的列头
footnotes       ((1) V_OUT(nom)..., ...)   ← 所属表的脚注（整份继承）
text            PARAMETER: V_UVLO1(IN) | ... | 2.7 | 6.5 | V   ← 自己这行的内容
```



## 2. 合并去重 → 分批 → 送 LLM，逐词解释

**合并去重**：Path A（章节遍历）和 Path B（检索补盲）会捞到相同的块——比如 PSRR 行既在电特性表遍历结果里，又被 BM25 搜出来过。合并方式就是昨天代码里的 `blocks_by_id` 字典：**以 chunk_id 为键**，重复的第二次出现直接被覆盖（`if block.chunk_id not in blocks_by_id`），天然去重。之后统一按 `(page, sequence)` 排序恢复阅读顺序。

**按字符预算分批**（`_build_batches`，实测 134 块 → 6 批）：

```text
第一步：按 section_domain 分桶（6 个批次正好对应 6 个域桶）
第二步：每个桶内按域过滤参数（batch2 只带 2 个参数，batch3 带全部 3 个）
第三步：桶内顺序装箱——逐块累加字符数（len(text) + 表头长度 + 120 每块开销），
        超过 batch_max_chars=12000 就封箱开新批
```



实测数字完全吻合：batch3 31 块 6330 字符（没超 12000，继续装到 31 块自然截止）、batch4 24 块 7549、batch5 20 块 5744——电特性表太大装不下就拆成 3 批。**同域同批**是刻意设计：同表的行共享表头和脚注上下文，拆散了 LLM 就看不到列头了。

**怎么送给 LLM**：每个批次独立构造一个 prompt（`format_extraction_prompt`），结构是：

```text
[系统提示词] 你是参数抽取引擎…输出单个 JSON…
[用户提示词]
  文档名称 / 批次语义域 / 目标型号
  【目标参数定义】  key=… | 符号=[…] | 别名=[…] | 允许域=[…] | 基准单位=…   ← 每参数一行
  【候选证据块】
  --- [domain=electrical_characteristics | section=6.5 … | page=7] ---
  表名: … ; 表头: PARAMETER | MIN | TYP | MAX | UNIT
  [chunk-xxx | page=7 | domain=… | type=table_row] PARAMETER: V_DO | … 155 | 250 | mV
  [chunk-yyy | page=7 | …] PSRR | … 42 | dB
  [脚注] (3) The recommended output capacitors…
```

每个批次一次 LLM 调用（默认并发 3），返回的候选带它引用的 chunk_id，回 normalizer 校验。**“整块送 LLM”的准确含义是：按域分批、每批独立一次调用，而不是把 134 块塞进一个巨型 prompt**。

## 3. 现在用什么 LLM、上下文会超预算吗

**当前用的是 aione 平台的 `RCH_SYS_YJQ_GLM_5_3`**（`.env` 里 `DATASHEET_LLM_URL=https://wxai-rch.zx.zte.com.cn/v1`），配置上下文窗口 100k、max_tokens 8192。

**会不会超预算——按现有机制，几乎不可能，且有三层防线**：

| 防线 | 机制 | 效果 |
|---|---|---|
| 输入侧装箱上限 | `batch_max_chars=12000` 字符/批 | 每批输入硬上限约 1.2 万字符 ≈ 6~8k token，加目标参数定义几百 token，远低于 100k 窗口 |
| 批次数无上限 | 超了就多分几批（实测 TI 手册 3 参数也只是 6 批） | 手册再厚（几百页、几十个域章节）也只是批次变多、并发跑，单批尺寸不变 |
| 输出侧 max_tokens | `max(8192, 2048)` | 输出 JSON 被截断的风险存在（一批 30 行 × 每条候选 ~300 token ≈ 9k），但装箱时 12000 字符输入对应输出一般 ≤8k，且 format 错误有“回传错误让模型重试”的恢复机制 |

真正需要留意的边界（也是设计上已知的取舍）：**单行超长表格**。如果某一行自己就超过 12000 字符（真出现过 27k 字符的疯表行），装箱逻辑会把它单独成批且无法再切——这种情况输入会超预算报错，整批失败记录，不会拖垮其他批次（失败半径隔离在一批）。这是已知取舍，等真实语料里高频出现时再考虑行内截断策略（比如表格行按单元格切分送审）。

一句话总结：**整表进候选（不预筛行）→ chunk_id 去重 → 按域分桶 + 12000 字符装箱 → 每批一次独立调用**；GLM 5.3 的 100k 窗口下单批 1.2 万字符有 8 倍以上余量，超预算风险被装箱机制压到了“单个畸形超长行”这种极端情况，且有批次级失败隔离。




两个问题都有实测数据了，逐个说清：

## 一、切块粒度：表格不是一整块，是**一行一块**

直接查了 TI 手册在库里的 769 个块，类型分布：`table_row: 297` / `paragraph: 196` / `figure: 134` / `heading: 111` / `list: 31`。**没有任何“整表”类型的块**——每张表被拆成一行一个 `table_row` 块。

看真实存储形态（PSRR 所在的那张表，共 27 行）：

```text
[paragraph]  'Over operating junction temperature range...'   ← 表前说明文字，单独一块
[table_row]  'PARAMETER: V_UVLO1(IN) | ... | MIN 2.7 | MAX 6.5'  ← 第1行
[table_row]  'PARAMETER: V_HYS1(IN) | ...'                       ← 第2行
[table_row]  ...（27 行各自一块）
```

每个行块**自带完整上下文**（这是 normalization 阶段就注入的，不是抽取阶段拼的）：

| 字段 | 内容 | 作用 |
|---|---|---|
| `parent_id` | 指向所属表的 ID（27 行共享同一 parent） | 知道“我们来自同一张表” |
| `table_title` | “6.6 Electrical Characteristics: TPS7A8400A” | 表名 |
| `column_headers` | 9 列（PARAMETER/COND/MIN/TYP/MAX/UNIT...） | 行文本自带列语义 |
| `footnotes` | 该表脚注列表 | 行继承表的脚注 |
| `page/bbox | 该行所在页与区域 | 证据定位 |

行文本本身是“列名：值”拼接的增强文本（`PARAMETER: PSRR | ... | f = 10 kHz ... | 42 | dB`）——**单块离开表格也能自解释**。跨页续表已被合并（同一 parent 贯穿），超 200 行的表会被居中截断。

为什么按行不按整表切？三个原因：① 整表塞不进 embedding（TI 那张电特性表 33 行×9 列，整表远超 token 限制）；② 检索需要行级命中（搜 "PSRR" 就该命中那一行，而不是返回 33 行的大 blob）；③ 证据定位要行级精度（引用到具体行+页码）。**但这也埋下一个隐患，正好衔接你的第二问**。

## 二、“两条路捞到相同的块”怎么理解

你的疑问有道理——**Path B（检索）并不是只搜非表格区**。刚才实测：在 ES 里 BM25 搜 "PSRR"，返回的 5 块里 **4 块是 `table_row`**（score 54~55.7，正是 PSRR 那 4 行），只有 1 块是第 40 页的段落。原因：切块时每行都生成了 `retrieval_text`（"表名+列头+行内容+脚注”的增强文本）进 ES 索引——**表格行本来就是为检索设计的，检索当然能搜到表格行**。

所以“相同的块”是这样发生的：

```text
Path A（章节遍历）：电特性章节 → 整表 27 行全部入池（含 PSRR 那 4 行）
Path B（检索补盲）：搜 "PSRR" → 恰好命中同一张表的 4 行（同一批 chunk_id）
                      ↓
合并：blocks_by_id 字典按 chunk_id 去重
        → PSRR 行只保留一份（Path A 先入，Path B 的重复被跳过）
```

**Path B 的真正价值不是捞表格（表格 Path A 已经整表覆盖了），而是捞“散落在表格之外”的目标信息**——比如某参数写在应用说明的段落里（第 40 页那段 LDO 应用的段落就是典型）、写在脚注里、写在没有标准章节标题的地方。实测里那个 p40 段落块就是 Path B 独有贡献的例子。

顺带说这个设计的深层逻辑：**Path B 是兜底保险，正常手册 Path A 就够了**。如果某手册章节标题很怪（"§8.1.1.7 Capacitor Requirements"这种，正则可能归错域），Path A 漏掉的区域，检索凭关键词还能捞回来——两条路互为冗余，这正是方案里“候选召回层”可靠性的来源。

回答你上一个问题的遗留点：**这也解释了为什么去重必须以 chunk_id 为键**——两条路捞到的“同一行”是同一个物理块（同 id），去重后证据唯一、送 LLM 不重复计费；而不同的行（parent 相同）不会被误去重，因为 id 不同。





用一个具体比喻 + 真实数据，把这两层拆开讲。

## 分桶和装箱是两件不同的事

**分桶（by domain）解决“哪些块归在一起、带着哪些问题”**；**装箱（12000 字符）解决“一箱最多装多少”**。顺序永远是：先分桶，桶内再装箱。

### 第一层：按 section_domain 分桶——“按主题分区”

`section_domain` 是每个块身上贴的**主题标签**（切块时按所在章节的标题自动打的）：`electrical_characteristics`（电特性）、`recommended_operating`（推荐工况）、`pin_functions`（引脚说明）、`application_notes`（应用说明）……

分桶就是把候选块**按标签分成几堆**，而不是一锅粥。为什么必须分？因为**每个域送审时要带上“这个问题域里该找什么参数”**——

| 桶 | 里面是什么 | 带去问 LLM 的问题 |
|---|---|---|
| recommended_operating | 推荐工况表的 15 行 | "这些行里找**供电电压**和**最小输出电容**" |
| electrical_characteristics | 电特性表的 75 行（太大，拆 3 箱） | "这些行里找**供电电压、压差、最小输出电容**" |
| pin_functions | 引脚表的 17 行 | "这些行里只找**最小输出电容**"（压差不会写在引脚表里，不问） |
| application_notes | 应用章节的 27 行 | "这些行里只找**最小输出电容**" |

"桶内按域过滤参数”就是这个意思：**每个桶送审时携带的参数清单是按域裁剪过的**。`dropout_voltage` 的定义里 `allowed_domains=['electrical_characteristics']`——它在引脚桶、应用桶里根本不会被问及（省 token + 防止 LLM 在错误的地方硬找一个不存在的参数）。这就是为什么 batch1 只带 1 个参数、batch3 带全部 3 个——**不是随机，是每个桶只问在这个域里合法的问题**。

### 第二层：桶内装箱——12000 字符的“装箱算法”

分完桶后，每个桶是一个**块序列**（按页码+阅读顺序排好）。装箱就是按顺序把它们装进“每箱最多 12000 字符”的箱子：

```python
for block in 桶内块:                          # 顺序遍历（保持阅读顺序）
    这块多大 = len(block.text) + 表头长度 + 120  # 120 是每块的固定开销（chunk_id/页码/域标签等 prompt 包装）
    if 箱里已有块 and 箱内累计 + 这块 > 12000:      # 装不下且箱里已有东西
        封箱 → 生成一个批次                      # 当前箱提交为一个 CandidateBatch
        开新空箱
    这块装进当前箱
遍历结束，最后一箱（哪怕不满）也封箱提交
```

用电特性桶（75 块 / 19623 字符）走一遍：

```text
块1..块31   累计 6330 字符 → 下一个块加上就超 12000 → 封箱 → batch3（31块）
块32..块55  累计 7549 字符 → 同上 → 封箱 → batch4（24块）
块56..块75  累计 5744 字符 → 遍历结束 → 封箱 → batch5（20块）
```

其他桶每个都不到 12000，所以一桶一箱。最终 4 个桶 → 6 箱 = 6 次 LLM 调用。

**三个细节的设计意图**：

1. **顺序装箱（不打乱）**：箱内块保持“第 5 页 → 第 6 页 → 第 7 页”的阅读顺序，同表的行大概率落在同一箱LLM 看到的是连贯的表格片段，不是洗乱的扑克；
2. **块不跨箱**：一块要么整个在这箱，要么整个在下箱（不会被拦腰截断）——保证每个 chunk_id 的完整性和证据可回溯；
3. **每箱独立调用**：6 箱 = 6 次独立 LLM 请求（默认并发 3 跑），一箱失败只重试那一箱。

### 为什么是 12000？—— 不是上下文限制，是质量与失败半径的平衡

12000 字符 ≈ 6~8k token，对比 GLM 100k 的窗口，**离“装不下”还得远**。设这个值的真实考量是：

- **输出配额**：一批输入 12k 字符若含 30 行表，LLM 要输出的候选 JSON 可能到 8~9k token，逼近 max_tokens=8192——输入再大输出就会截断；
- **注意力质量**：一批塞 50 行，模型漏行/串行的概率上升；小批次逐表审读，抽取质量更稳；
- **失败半径**：一批 JSON 格式坏了，重跑的只是这 12k 字符的批次，不是整册。

所以你看到的 6 箱尺寸（1335 / 5363 / 5744 / 6330 / 7549 / 7894）都在 12000 内——预算是**上限保障**而非目标，桶小就自然装得少。

**一句话串起来**：域 = 主题分区（决定每区问哪些参数）→ 箱 = 每区内部的运输单位（12000 字符封顶、顺序不乱、块不切半）→ 每箱一次 LLM 调用。分桶管“相关性”，装箱管“吞吐与稳定”。






归属关系是这个系统里最核心的一套机制，我把它总结成**“一条轴、两张名片、一份简历”**来讲——整个归属体系就三个动作：给块定位、给块贴标签、给参数声明活动范围。

## 总览：三层归属关系

```text
第①层  块属于哪个章节         → heading_path（结构归属，切块时定死）
第②层  块属于哪个语义域       → section_domain（主题归属，正则分类）
第③层  参数允许在哪些域找     → allowed/excluded_domains（声明归属，模板定义）
                                    ↓
              三者在 locate() 汇合：块.域 ∈ 参数.allowed → 这块送审给这个参数
```

## 第①层：块属于哪个章节——heading_path（结构归属）

这是**物理归属**，在 MinerU 解析 + `DatasheetNormalizer` 切块时就定死了，之后永不改变。

- MinerU 解析 PDF 时恢复阅读顺序，输出每个块的标题层级（"6 Specifications > 6.5 Electrical Characteristics"）；
- 切块时每个块（段落/表格行/图）都继承**当时的标题路径**存进 `heading_path` 字段——表格的 27 行全部带着同一条标题路径，因为它们物理上在同一章节内；
- reading 模块再按 heading_path 把块归拢成 `section_id`（跨页同名章节合并，首个标题前的内容归入合成的前言节）。

这一层回答的是“**这块纸在手册的哪一章**"——是纯几何/结构事实，跟参数没有任何关系。

## 第②层：块属于哪个语义域——section_domain（主题归属）

`heading_path` 只是路径字符串，还回答不了“该不该拿它找压差”。于是抽取模块用**正则分类器**把每条路径（连同表名、列头）翻译成 9 个标准语义域之一：

```text
_DOMAIN_RULES（locator.py:24）：9 组手工正则，中英双语
  absolute_max_ratings   ← "absolute max / maximum ratings / 绝对最大额定..."
  recommended_operating  ← "recommended operating / 工作条件..."
  electrical_characteristics ← "electrical characteristics / specs / 电气特性..."
  switching_timing / thermal / pin_functions / package_ordering / application_notes
  other（都不命中时）
```

分类时的**优先级**很讲究（`classify_section_domain`）：先试表名（最具体），再试标题路径的**叶子**（最近标题），再试完整路径；行级还有一个二次启发——列头里出现 Min/Typ/Max/Unit 等两个以上特征词，即使标题没中规则也判为电特性表。**块级还会“精化”一次**：读到块时用块自己的表名/列头再分类一次，比章节级标签更精确（chapter 是电特性，但某行所在子表可能是封装订购表）。

这一层回答的是“**这块内容在讲什么主题**"。注意它同样是确定性程序——正则 + 词表，没有 LLM。

## 第③层：参数允许在哪找——allowed/excluded_domains（声明归属）

前两层是“块是什么”，这一层反过来：**参数声明自己“该去哪查、绝不去哪查”**。每个参数模板（`ParameterSpec`）里两份声明（`profiles.py` 里 46 处）：

```python
# dropout_voltage（压差）
allowed_domains:  [electrical_characteristics]           # 只认电特性表
excluded_domains: [absolute_max_ratings]                 # 绝对禁止碰绝对最大额定表

# min_output_capacitor（最小输出电容）—— 宽松型
allowed_domains:  [recommended_operating, electrical_characteristics,
                   pin_functions, application_notes]     # 四个地方都合法（电容要求常写在多处）
```

这份声明是**领域知识的显式编码**，来源就是调研里的教训：压差这种参数在 Abs Max 表里有一个完全不同含义的数值（极限损坏阈值 vs 正常工作压差），不声明 exclusion 就会发生 Abs Max 抢占。**“参数要去哪查”不是运行时猜的，是人在模板里预先写死的领域规则。**

## 三层在 locate() 汇合：归属匹配的执行

前面说的“分桶时桶内过滤参数”，就是三层撞在一起的时刻：

```python
# locator._build_batches（简化）
for domain, blocks in 按域分好的桶:
    eligible = [spec for spec in 参数清单
                if domain not in spec.excluded_domains          # ③ 此域不被参数禁止
                and (not spec.allowed_domains                   # ③ 或参数未限制域（全域合法）
                     or domain in spec.allowed_domains)]
    # → 这个桶的 LLM 请求只带 eligible 参数
```

以昨天实测数据为例走一遍：`dropout_voltage` allowed=[electrical] → 电特性桶（3 箱）都带它；引脚桶、应用桶、推荐工况桶**都不带它**（它不可能在那儿）。而 `min_output_capacitor` allowed 含四个域 → 四个桶都带。**“这个参数要去哪查”的执行 = 参数声明 ∩ 块的域标签**。

还有一个容易被忽略的细节：**匹配失败 ≠ 什么都不做**。若某参数的 allowed 域一个候选都没产出，任务不会静默丢失——它在结果里以 `not_found` 事实落库（记录“查过这个域、没有”），查询端 `include_not_found=true` 能看到。归属机制的完整性包含“如实报告查过没有”。

## 兜底关系（防止归属判断出错的保险丝）

归属判断本身可能出错（标题起得怪、正则没盖住），所以有三道保险：

1. **块级精化**：章节域判错时，块自己的表名/列头可能判对（chapter 是 application，但那行在一张 MIN/TYP/MAX 表里 → 精化为电特性）；
2. **Path B 检索补盲**：正则没把块分进任何 allowed 域时，ES 凭参数别名仍能把它捞回来（昨天 p40 应用段落就是这样进候选的）；
3. **Fallback 全文前 12 节**：两条路全空时读前 12 个含表章节，宁多送不错杀——送多了 LLM 不认就是 not_found，漏送了就真丢了。

## 一句话总结

**块的归属在切块时就由 heading_path（结构）+ 正则分类（语义）双重定死；参数的归属由模板里人工声明的 allowed/ex_domains 显式定义；运行时把两者做集合匹配（块.域 ∈ 参数.allowed）就得到了“这个参数去哪些块找”。全程确定性程序，LLM 只在最后对匹配好的候选做行级识别——归属判断永远不给模型猜，这就是域隔离能防 Abs Max 抢占的根本原因。**