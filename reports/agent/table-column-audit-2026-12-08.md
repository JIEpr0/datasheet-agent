# 表格列位审计（第一层，只读）

日期：2026-12-08
范围：36 份有结构化产物的手册（ADS131M04 走 pdftotext，无 `structured_content`，不在内）
脚本：`dataset/external/datasheet-rag/column_audit.py`
产物：`reports/agent/table-column-audit.jsonl`、`table-column-audit-summary.json`

## 1. 方法

对每张表：

1. 用 MinerU `structured_content.json` 的表格 bbox 定位到 PDF 页面；
2. 用 `pdftohtml -xml` 取页面词坐标（右边缘 = left + width，数值列右对齐更稳定）；
3. 做三类检查：
   - `header_merge`：表头单元格同时包含两个以上 MIN/TYP/MAX 标签；
   - `same_column`：同一行两个数值落在同一列中心（间距 ≤5px）；
   - `order_inversion`：按 HTML 判定的 MIN/TYP/MAX 的 x 坐标出现逆序（>5px 容差）。

只读，不修改解析结果；禁止复制文本的 PDF 用 pypdf 去限制后再读。

## 2. 结果

| 指标 | 值 |
|---|---:|
| 手册 | 36 |
| 表格 | **1908** |
| `header_merge` | **0** |
| `same_column` | **0** |
| `order_inversion` | 2（人工核对后均为误报） |
| 页面不可读 | 4（STM32F103RB p1、STM32L476RG p258/263/264） |

### 两条 order_inversion 的人工核对

| 文档/页 | 审计认为 | PDF 坐标实测 | 结论 |
|---|---|---|---|
| THVD1450 p10 | TYP 在 MAX 右 | `0.2` 右边缘 710、`0.4` 右边缘 756（0.2 在左） | **误报**：同一组数值在相邻两行重复出现，审计锚到了上一行 |
| TJA1051 p9 | MIN 在 TYP 右 | `40`@603、`70`@672、`100`@732（左→右递增） | **误报**：CANH/CANL 两行数值集合相同，锚错行 |

扣除误报后：**1908 张表未发现列位错误**。

## 3. 结论

1. MinerU 的列归属在本批语料上是稳定的；此前暴露的 "Min 8.8 / Typ 8.8" 不是解析列位错，而是**归一化阶段 colspan 展开**把空 MIN 复制了一份——该问题已在 `tables.py` 修复并有回归测试。
2. 不需要第二层"自动修复"：没有可修的样本；强行按"右对齐 = MIN/TYP/MAX"重排反而会引入新错误。
3. 审计本身保留为常规检查：以后换解析器、升级 MinerU、调整归一化，都可以跑一遍对比异常数。

## 4. 局限

- 4 页 pdftohtml 读取失败（大页面/复杂矢量），未纳入；
- 审计只能发现"几何上明显矛盾"的情况，不能证明每个值语义正确；
- 两张误报表已记录，后续可改进为"按条件单元格精确锚行"。

## 5. 对 #3 的最终口径

> 表格列位在 1908 张表上未发现结构性错误；历史 Min/Typ 问题是归一化展开缺陷，已修复并回归。
> 不引入 Docling（参数不稳、速度更慢），不做自动修复，保留只读审计作为回归哨兵。
