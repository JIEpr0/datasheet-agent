# 问题、修改过程与取舍

本轮从功能分支`04cb343`开始。开发提交`4f77ebd`、`90bc3b7`、`9dd9bdf`；
中间运行发现M03操作数整理超时后增加`3cf640d`，最终修改后全部题冻结为`3cf640d`。
原始Chat默认路径、参数提取、解析、归一化、检索索引及第三方依赖保持原状。

| 优先级 | 已确认问题 | 修改 | 可核对的代码/验证 |
|---|---|---|---|
| P0 | 每册都收到完整多型号问题，产生别册缺项 | 一次生成按册任务；固定字段ID，跨册任务留给主图 | `review_planning.py`、`review.py:investigate`；按册范围测试 |
| P0 | 整册最后一次性交付，超时后中间结果消失 | 共用证据的字段分组；完成组及时保存，后续取消保留原文和已完成结果 | `field_workflow.py:_investigate_groups`、`review.py:check_planned_document`；超时保留测试 |
| P0 | 在途模型调用吞掉收尾预留时间 | 查证与收尾均有截止时间，慢调用取消后进行有界收尾 | `review_budget.py`；慢模型测试 |
| P0 | 同请求重复读取同一完整证据 | 按文档ID、chunk ID及读取选项缓存；并发重复读取合并，请求结束释放 | `evidence_cache.py`；并发/跨文档/读取选项隔离测试 |
| P1 | 不相关适用性前置项阻塞独立事实 | 规划只保留真实业务依赖，事实保留原文条件；同表字段保留独立验收ID | `field_models.py`、`field_workflow.py`；寄存器事实与封装歧义隔离测试 |
| P1 | 参数已查到但遗漏共同范围/跨册判断 | 独立推导任务绑定前提ID；明确的Min/Max直接形成操作数，交集用Decimal计算，定性判断单独归纳 | `review_derivation.py`、`review.py:aggregate_planned`；交集、空集、负号、伪造操作数与条件不兼容测试 |

## 复用成熟实现方式

- [LangGraph orchestrator-worker](https://docs.langchain.com/oss/python/langgraph/workflows-agents)：继续使用已有独立子图、有界调度和主图汇合，没有迁移框架。
- [LlamaIndex SubQuestionQueryEngine](https://github.com/run-llama/llama_index/blob/main/llama-index-core/llama_index/core/query_engine/sub_question_query_engine.py)：借鉴子问题与目标查询器绑定；其失败过滤与本项目保留缺项的要求不同，未直接替换。
- [Haystack异步Pipeline](https://github.com/deepset-ai/haystack/blob/main/haystack/core/pipeline/pipeline.py)：借鉴完成即收集的结果组织方式。

## 技术取舍

1. 一字段一Agent改为同证据组共用查证；仍逐字段检查完成状态。规划会增加一次模型调用，速度收益需看本轮实测。
2. 多册计划默认开启，可用`DATASHEET_REVIEW_PLANNING_ENABLED=0`回退。单册字段工作流仍默认关闭，原Chat不受影响。
3. 数值推导仅覆盖当前问答需要的同单位区间交集；不引入通用公式执行或参数库。操作数引文与数值验证能约束输入，条件是否语义可比仍由查证与复核确认。
4. 程序比较负责交付完整事实，派生结论置前；小任务可能因规划/比较增加耗时。结果同时记录覆盖、状态、调用数与时延，不能只取其中一项宣称提升。
5. q017仍有一份原题资料未就绪，所有旧参考与缺册记录保留。资料缺失与软件执行失败分别记录。

## 交付检查

- 完整隔离数据库检查：604通过、1跳过、4可选实时模型项未执行，34.25秒，见`tests-final.log`。
- Ruff、mypy（76个源文件）和`uv lock --check --offline`通过，无新增依赖。
- 首次完整检查发现3条旧测试仍使用单字段输入/旧串行入口，更新mock协议与完成顺序断言后通过；并发、预算和失败保留断言继续保留。
- `deployment/evaluate_workflow_case.py`为真实回归入口。输入SHA/就绪状态/块数先核验，原始输出禁止覆盖。
- 代码与评测结果使用不同提交；本报告的性能/覆盖结论以最终`README.md`、`summary.json`及完整原始配对为准。

## 中间运行发现的问题

9dd9bdf虽然用程序计算交集，但仍等待模型把已知端点重新整理为操作数。M03这一环节达到18秒上限，
没有交付交集，因此停止继续派发。已经运行的17条记录完整保留在`intermediate-9dd9bdf/`。
修正为明确表达直接形成操作数后，同一事实离线回放约0.003秒得到4.5～36 V。
最终修改后24题和q017全部重新运行，不拼接中间版的新答案；9条完全同口径的旧版结果复用，其他旧版补齐。
