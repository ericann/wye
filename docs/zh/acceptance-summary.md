# Wye 2.0 发布验收 — 公开摘要

> **验收快照：** 2026-12-18  
> **构建版本：** Wye 2.0.0+build.3146  
> **证据类型：** 历史发布验收记录  
> **重要说明：** 本文是有明确范围的验收摘要，不代表所有计划测试均已通过，也不代表当前产品的全部能力均已完成验证。

## 已执行的检查

记录的发布检查包括：

- TypeScript 类型检查：通过。
- 单元测试：74 个测试文件，共 658 条测试通过。
- 浏览器冒烟测试：Development 与 Release 构建均通过。
- 真实 Salesforce 测试 Org：执行并检查了四种 Permission 分析视角。
- 平台工作流包括分页 SOQL、REST 方法检查、Bulk Query，以及 Bulk Ingest 的 INSERT / UPDATE / DELETE 路径。
- Permission CSV 导出与检索到的记录访问证据进行了核对。
- 报告 HTML 已生成，并调用了浏览器打印流程。

## Permission 专项验收矩阵

Permission 专项矩阵共 323 条用例，记录状态如下：

| 状态 | 用例数 |
|---|---:|
| PASS | 151 |
| FAIL | 3 |
| PARTIAL | 10 |
| NOT VERIFIABLE | 1 |
| BLOCKED | 158 |
| **总计** | **323** |

该矩阵并未全部执行。BLOCKED 和 NOT VERIFIABLE 不能算作通过。原报告将三条 FAIL 归类为产品范围或文案口径不一致，而不是权限计算缺陷。此处仅复述该报告中的归类，不应将其扩大解释为其他场景的结论。

## 平台与导出验证边界

- 在记录的测试 Org 中执行了 Bulk Query，以及 INSERT、UPDATE、DELETE 路径。
- UPSERT 成功路径未验证，因为测试 Org 没有为该场景提供合适的 External ID 字段。
- HARD DELETE 成功路径未验证，因为测试用户缺少 Salesforce 要求的权限。
- 浏览器打印视图已生成，但没有人工验证操作系统打印对话框中的最终“另存为 PDF”步骤。

## 512 条验收框架

另行定义了一套 512 条用例的验收框架：

- Permission：307 条
- Platform：175 条
- Release & Security：30 条

在本次快照对应的记录中，该框架状态为 **NOT RUN**。512 是计划用例数量，不是通过数量。

## 如何理解这些证据

本摘要区分实现证据、已执行验收证据和剩余验证：

- **实现证据**：说明代码与架构已经存在。
- **已执行验收证据**：说明记录版本和 Org 中实际执行了哪些检查。
- **剩余验证**：包括 BLOCKED、未验证、部分完成及尚未运行的用例。

Permission Intelligence 的结论应结合当前评估器支持范围，以及每次分析结果中的 Coverage 解读。本验收记录不代表完整重建 Salesforce 的所有共享机制，也不代表长期 Metadata Intelligence 已经完成。

当前交付能力请参阅[更新日志](../changelog.html)、[功能介绍](../features.html)和[使用文档](../documentation.html)。
