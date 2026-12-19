# Wye Product Roadmap | 产品路线图

> **Long-term direction:** Understand Salesforce Orgs through metadata, permissions and operational context to support sustainable data governance and effective use.
>
> **长期方向：** 基于 Metadata、Permission 和运行上下文深入理解 Salesforce Org，支持持续的数据治理与有效使用。

This roadmap describes product direction, not guaranteed release dates or claims that planned capabilities are already shipped. The strategic vision and capability model remain stable; releases are milestones that advance them.

本路线图描述产品方向，不构成发布日期承诺，也不代表规划能力已经交付。长期愿景与能力模型保持稳定；每个 Release 都是推动其实现的阶段性里程碑。

## Strategic capability model | 战略能力模型

### Foundation — Multi-Org Workspace | 基础：多 Org 工作空间

Establish a unified, explicit working context across Salesforce Orgs. Continue improving Org identity, session reliability, environment switching and the operational workspace for supported Salesforce workflows.

在多个 Salesforce Org 之间建立统一、明确的工作上下文。持续完善 Org 身份、Session 可靠性、环境切换，以及承载受支持 Salesforce 工作流的统一工作空间。

### Intelligence pillar — Permission Intelligence | 智能支柱：权限智能

Deepen the model-driven explanation of effective access. Improve provider resolution, permission evaluation, record-access evidence, scenario consistency, auditability and validation quality.

深化基于模型的有效访问解释能力，持续完善 Provider 解析、权限评估、记录访问证据、场景一致性、审计能力和验证质量。

### Intelligence pillar — Metadata Intelligence | 智能支柱：Metadata 智能

Progress from metadata discovery and structural inspection toward richer Org understanding. Build explicit resource models, broaden metadata coverage, establish evidence-backed relationships and progressively support dependency and impact analysis.

从 Metadata 发现和结构检查出发，逐步深化 Org 理解。建立明确的资源模型、扩大 Metadata 覆盖范围、形成有证据支撑的资源关系，并逐步支持依赖和影响分析。

## Wye 2.0 — Current documented baseline | 当前文档化基线

Wye 2.0 is a significant milestone in the evolution toward Org Context Understanding:

- Multi-Org Workspace provides the foundation for working across authorized Orgs.
- Permission Intelligence has reached a substantial implementation milestone with four analysis perspectives and a model/evidence-oriented result structure.
- Metadata Search and Describe-based structural information provide the current resource-discovery foundation for future Metadata Intelligence.
- Workspace hosts supported SOQL, REST and Bulk data workflows as operational capabilities.

Wye 2.0 是迈向 Org Context Understanding 的重要阶段：

- Multi-Org Workspace 为跨授权 Org 工作提供基础。
- Permission Intelligence 已形成具有实质内容的实现里程碑，包含四种分析视角及面向 Model / Evidence 的结果结构。
- Metadata Search 和基于 Describe 的结构信息构成未来 Metadata Intelligence 的当前资源发现基础。
- Workspace 承载受支持的 SOQL、REST 和 Bulk 数据工作流，作为日常操作能力。

The documented baseline is not a claim that the long-term vision is complete. Check the Changelog, User Guide and acceptance reports for delivered scope and validation evidence.

当前文档基线不代表长期愿景已经完成。实际交付范围和验证证据应以 Changelog、User Guide 和验收报告为准。

## Release philosophy | Release 原则

Every release should identify:

1. Which strategic capability it advances.
2. What concrete user value is delivered now.
3. What code, automated tests, browser tests and real-Org evidence support the claims.
4. Which planned capabilities remain future work.

每次 Release 都应明确：

1. 推动了哪一项战略能力。
2. 当前为用户带来了什么具体价值。
3. 有哪些代码、自动化测试、浏览器测试和真实 Org 证据支撑交付声明。
4. 哪些能力仍属于后续方向。

## Status conventions | 状态口径

- Roadmap describes intended direction, not current availability.
- Changelog records shipped functionality.
- Documentation describes supported workflows and their boundaries.
- Acceptance reports record executed validation; planned test cases are not passed tests.
- The Chrome Web Store listing is the source for the version currently distributed to users.

- Roadmap 描述规划方向，不代表当前已经可用。
- Changelog 记录实际交付功能。
- Documentation 说明支持的工作流及其边界。
- 验收报告记录实际执行的验证；计划测试用例不等于已通过测试。
- Chrome Web Store 页面是用户当前获取版本的来源。
