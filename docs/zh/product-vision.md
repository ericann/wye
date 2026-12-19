# Wye 产品愿景与战略基线

## 产品愿景

以 Salesforce Metadata 和 Permission 为基础，帮助企业深入理解 Org 中的数据结构、访问关系及其使用上下文，推动数据得到合理、持续的治理与有效使用，使数据能够高效服务于企业业务目标和业务流程。

## 产品使命

帮助 Salesforce 专业人员基于 Metadata 和 Permission 上下文理解、使用和分析 Org，为技术判断、配置管理和数据治理决策提供依据。

## 产品原则

- **Context before Action** — 理解上下文，再采取行动。
- **Facts before Conclusions** — 基于事实与证据形成结论。
- **Intelligence over Isolated Tools** — 通过能力组合形成理解，而非孤立工具堆叠。
- **Governance through Understanding** — 通过深入理解 Org，支持合理、持续的数据治理。

## 战略能力模型

Wye 由一个工作基础和两个智能能力支柱构成。三者相互连接，但成熟度并不相同。

### Multi-Org Workspace — 工作基础

在 Development、UAT、Production、Sandbox 和客户 Org 之间建立统一、明确的工作环境，保持 Org 身份和执行上下文清晰。Workspace 同时承载 SOQL、REST 和 Bulk 等受支持的日常操作能力。

### Permission Intelligence — 当前重要成果

连接 Profiles、Permission Sets、Permission Set Groups、组件与 Muting、Object Permissions、Field-Level Security，以及当前支持的记录访问上下文和证据，解释有效访问。

四个分析视角：User Access；User Compare（恰好两名不同的内部用户）；Resource Exposure；Record Exposure。

其战略价值不只是生成权限矩阵，而是建立一致的分析模型，保留 Provider 身份，区分原始事实与评估结果，并使证据和覆盖范围可解释。具体支持范围与验证状态以版本文档和验收证据为准。

### Metadata Intelligence — 持续深化方向

从 Metadata 发现和结构检查出发，逐步深化对 Org 结构、配置和有证据支撑的资源关系的理解。

当前 Metadata Search 和基于 Describe 的能力构成资源发现与结构检查基础；它们不代表完整 Metadata Intelligence 或广泛依赖分析已经交付。

## 能力如何协同

Multi-Org Workspace 建立工作发生的环境，并保持 Org 上下文明确。Permission Intelligence 解释该上下文中的访问关系。Metadata Intelligence 逐步解释 Org 中有哪些资源、如何构成以及彼此如何关联。三者共同建立 **Org Context Understanding**，进而支持 **Data Governance & Effective Use**。

这是战略能力关系，不代表每个阶段都已在当前版本完整实现。

## Release 演进原则

愿景、使命、产品原则和战略能力模型保持稳定。每个 Release 都是推动它们实现的阶段性里程碑。

每次 Release 都应说明推动了哪一项战略能力、当前为用户带来了什么具体价值、有哪些实现和验证证据支撑交付声明，以及哪些能力仍属于后续规划。

Changelog 记录实际交付功能；User Documentation 说明支持的工作流；Acceptance Reports 记录实际执行的验证；Roadmap 描述规划方向。

## Wye 2.0

Wye 2.0 是迈向 Org Context Understanding 的重要阶段：Multi-Org Workspace 提供工作基础；Permission Intelligence 已取得实质性实现进展；Metadata Search 和 Describe 构成未来 Metadata Intelligence 的当前资源发现与结构检查基础。

Wye 2.0 并不意味着长期愿景已经全部实现。
