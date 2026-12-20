<h1 align="center">Wye — Salesforce Workspace</h1>

<p align="center">
  <a href="https://chromewebstore.google.com/detail/wye-salesforce-workspace/ogblpnkmpfnmoefcekdfjgiocjdfdpam"><img src="https://img.shields.io/badge/Add%20to%20Chrome-Wye-1f6f8b?logo=googlechrome&logoColor=white" alt="Add Wye to Chrome"></a>
  <a href="https://ericann.github.io/wye/"><img src="https://img.shields.io/badge/Website-ericann.github.io%2Fwye-0f2a33" alt="Official website"></a>
  <a href="https://ericann.github.io/wye/documentation.html"><img src="https://img.shields.io/badge/Docs-documentation-4a5b63" alt="Documentation"></a>
</p>

<p align="center"><strong>One workspace across every Salesforce Org — and answers to “why can’t this user open this record” that come from actual record access, not from guessing in Setup.</strong></p>

<p align="center">一个跨所有 Salesforce Org 的工作空间。“这个用户为什么打不开这条记录”——答案来自记录级实际访问，而不是在 Setup 里猜。</p>

![Wye workspace — SOQL editor, current Org and working context in one surface](docs/assets/journal/wye2-architecture-evolution.jpg)

## What it does today | 当前已交付的能力

- **Multi-Org workspace** — Development, UAT, Production, Sandbox and client Orgs in one place, with the target Org and execution context always explicit.  
  **多 Org 工作空间** — 把开发、UAT、生产、Sandbox 和客户 Org 放在同一处，目标 Org 与执行上下文始终明确。
- **Permission Intelligence** — explains effective access by connecting permission providers, PSG composition and Muting, object permissions, field-level security and supported record-access evidence. Four perspectives: User Access, User Compare, Resource Exposure, Record Exposure.  
  **权限智能** — 连接权限来源、PSG 组件与 Muting、对象权限、字段级安全与记录访问证据，解释有效访问。四个视角：User Access、User Compare、Resource Exposure、Record Exposure。
- **Everyday operations** — SOQL, REST and Bulk workflows without leaving the workspace.  
  **日常操作** — SOQL、REST 与 Bulk 流程，不离开工作空间。

![Permission Intelligence — evidence before conclusions](docs/assets/journal/why-read-03-permission-facts.jpg)

## Install | 安装

1. **[Add Wye from the Chrome Web Store](https://chromewebstore.google.com/detail/wye-salesforce-workspace/ogblpnkmpfnmoefcekdfjgiocjdfdpam)** — free, published by a verified Chrome Web Store publisher.
2. Open the side panel and connect your first Org.
3. Follow **[Start here](https://ericann.github.io/wye/start-here.html)** for the first supported operation.

1. **[从 Chrome 应用商店安装 Wye](https://chromewebstore.google.com/detail/wye-salesforce-workspace/ogblpnkmpfnmoefcekdfjgiocjdfdpam)** — 免费，由 Chrome 应用商店已验证的发行者发布。
2. 打开侧边栏，连接第一个 Org。
3. 按 **[Start here](https://ericann.github.io/wye/start-here.html)** 完成第一次受支持的操作。

Found a case where the permission analysis is wrong? Open an issue with the reproduction: https://github.com/ericann/wye/issues — wrong answers about access are the most valuable bug reports this project can get.

如果权限分析在你的 Org 上算错了，请带复现步骤开 Issue：https://github.com/ericann/wye/issues访问结论算错，是这个项目最需要的缺陷报告。

---

**English | 中文**

Wye is a Salesforce workspace built around a clear principle: understand the Org context before acting on it. It helps Salesforce professionals connect multi-Org work with deeper understanding of metadata, permissions and operational context.

Wye 是以 Org 上下文为核心的 Salesforce 工作空间。它将多 Org 工作与对 Metadata、Permission 和实际运行上下文的深入理解连接起来，帮助 Salesforce 专业人员更好地理解、使用和治理 Org。

## Product vision | 产品愿景

Wye's long-term goal is to enable the effective and sustainable governance and use of Salesforce data through a deeper understanding of Org metadata, permissions and operational context—so data can effectively support enterprise objectives and business processes.

Wye 的长期目标是以 Salesforce Metadata 和 Permission 为基础，深入理解 Org 中的数据结构、访问关系及其使用上下文，推动数据得到合理、持续的治理与有效使用，使数据高效服务于企业业务目标和业务流程。

## Strategic capability model | 战略能力模型

Wye is organized around one foundation and two intelligence pillars. They are connected, but they are not at the same maturity stage.

Wye 由一个工作基础和两个智能能力支柱构成。三者相互连接，但成熟度并不相同。

- **Multi-Org Workspace — Foundation | 多 Org 工作空间（基础）**  
  Establish a unified working environment across Development, UAT, Production, Sandbox and client Orgs. Keep Org identity and execution context explicit.  
  在 Development、UAT、Production、Sandbox 和客户 Org 之间建立统一工作环境，保持 Org 身份和执行上下文明确。

- **Permission Intelligence — Current milestone | 权限智能（当前重要成果）**  
  Explain effective access by connecting permission providers, PSG composition and Muting, Object Permissions, Field-Level Security and supported record-access evidence. Four perspectives: User Access, User Compare, Resource Exposure and Record Exposure.  
  连接权限来源、PSG 组件与 Muting、对象权限、字段级安全及当前支持的记录访问证据，解释有效访问。包含 User Access、User Compare、Resource Exposure 和 Record Exposure 四个分析视角。

- **Metadata Intelligence — Continuing evolution | Metadata 智能（持续深化）**  
  Progress from resource discovery and Describe-based structural inspection toward a richer understanding of Org metadata, configuration and evidence-backed relationships.  
  从资源发现和基于 Describe 的结构检查出发，逐步深化对 Org Metadata、配置及有证据支撑的资源关系的理解。

Workspace also hosts supported Salesforce operations such as SOQL, REST and Bulk workflows. These are operational capabilities within the foundation—not substitutes for the two intelligence pillars.

Workspace 同时承载 SOQL、REST 和 Bulk 等受支持的 Salesforce 操作。这些是工作基础中的操作能力，不应与两个 Intelligence 支柱混为一谈。

## Product philosophy | 产品原则

- **Context before Action** — make the target Org and working context explicit. | 理解上下文，再采取行动。
- **Facts before Conclusions** — derive conclusions from retrieved facts and traceable evidence. | 基于事实与证据形成结论。
- **Intelligence over Isolated Tools** — connect capabilities into coherent understanding. | 通过能力组合形成理解，而非孤立工具堆叠。
- **Governance through Understanding** — support sustainable governance through deeper Org understanding. | 通过深入理解 Org，支持合理、持续的数据治理。

## Explore Wye | 了解 Wye

- [Official website — English](https://ericann.github.io/wye/)
- [官方网站 — 中文](https://ericann.github.io/wye/zh/)
- [Product vision and strategy](https://ericann.github.io/wye/product-vision.html)
- [Features and capabilities](https://ericann.github.io/wye/features.html)
- [Documentation](https://ericann.github.io/wye/documentation.html)
- [Use cases](https://ericann.github.io/wye/use-cases.html)
- [Changelog](https://ericann.github.io/wye/changelog.html)
- [Product roadmap](./ROADMAP.md)
- [Privacy Policy](./Privacy%20Policy.md)

## Product status | 产品状态

The strategic model describes the enduring direction. Release documentation distinguishes delivered functionality, capability maturity and executed validation. The website describes the documented Wye 2.0 product baseline; the Chrome Web Store listing remains the source for the version currently distributed to users.

战略模型描述长期方向。版本文档分别说明实际交付能力、能力成熟度和已执行的验证。官网描述文档化的 Wye 2.0 产品基线；用户实际获取的版本以 Chrome Web Store 页面为准。

## Privacy and support | 隐私与反馈

Review the [Privacy Policy](./Privacy%20Policy.md) before using the extension. Never include Salesforce session cookies, access tokens, customer records or confidential Org configuration in public issues.

使用扩展前请阅读 [隐私政策](./Privacy%20Policy.md)。请勿在公开 Issue 中提交 Salesforce Session Cookie、访问令牌、客户记录或机密 Org 配置。
