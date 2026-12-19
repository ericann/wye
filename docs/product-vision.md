# Wye Product Vision & Strategic Foundation

## Vision

To enable the effective and sustainable governance and use of Salesforce data through a deeper understanding of Org metadata, permissions, and operational context, ensuring that data effectively supports enterprise objectives and business processes.

以 Salesforce Metadata 和 Permission 为基础，帮助企业深入理解 Org 中的数据结构、访问关系及其使用上下文，推动数据得到合理、持续的治理与有效使用，使数据能够高效服务于企业业务目标和业务流程。

## Mission

Help Salesforce professionals understand, operate and analyze their Orgs through metadata and permission context, providing a reliable basis for technical decisions, configuration management and data-governance decisions.

帮助 Salesforce 专业人员基于 Metadata 和 Permission 上下文理解、使用和分析 Org，为技术判断、配置管理和数据治理决策提供依据。

## Product philosophy

- **Context before Action** — make the target Org and working context explicit.
- **Facts before Conclusions** — derive conclusions from retrieved facts and traceable evidence.
- **Intelligence over Isolated Tools** — connect capabilities into coherent understanding.
- **Governance through Understanding** — support sustainable governance through deeper Org understanding.

## Strategic capability model

Wye is organized around one foundation and two intelligence pillars. They are connected, but they are not at the same maturity stage.

### Multi-Org Workspace — Foundation

Establish a unified, explicit working environment across Development, UAT, Production, Sandbox and client Orgs. Keep Org identity and execution context clear. Workspace also hosts supported SOQL, REST and Bulk workflows as operational capabilities.

### Permission Intelligence — Current intelligence milestone

Explain effective access by connecting Profiles, Permission Sets, Permission Set Groups, components and Muting, Object Permissions, Field-Level Security, and supported record-access context and evidence.

Four analysis perspectives: User Access; User Compare (exactly two distinct internal users); Resource Exposure; Record Exposure.

The strategic value is a consistent analysis model that preserves provider identity, separates facts from evaluated outcomes, and makes evidence and coverage interpretable. Exact supported scope and validation status are defined by release documentation and acceptance evidence.

### Metadata Intelligence — Continuing evolution

Progress from metadata discovery and structural inspection toward richer understanding of Org structure, configuration and evidence-backed relationships.

Current Metadata Search and Describe-based capabilities provide a useful discovery and structural-inspection foundation. They are not a claim that complete Metadata Intelligence or broad dependency analysis is already delivered.

## How the capabilities work together

Multi-Org Workspace establishes where work happens and keeps Org context explicit. Permission Intelligence explains access within that context. Metadata Intelligence progressively explains what resources exist, how they are structured and how they relate. Together, they build **Org Context Understanding**, which supports **Data Governance & Effective Use**.

This is a strategic capability relationship, not a claim that every stage is already fully implemented.

## Release philosophy

The vision, mission, product philosophy and strategic capability model remain stable. Releases are implementation milestones that advance them.

Each release should state which strategic capability it advances, what concrete user value is delivered now, what implementation and validation evidence supports the claims, and which planned capabilities remain future work.

The Changelog records shipped functionality. User documentation describes supported workflows. Acceptance reports record executed validation. The roadmap describes intended direction.

## Wye 2.0

Wye 2.0 is a meaningful milestone toward Org Context Understanding: Multi-Org Workspace provides the foundation; Permission Intelligence has reached substantial implementation; Metadata Search and Describe provide the current discovery and structural-inspection foundation for future Metadata Intelligence.

Wye 2.0 is not the completion of the long-term vision.
