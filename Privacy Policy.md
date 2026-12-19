# Privacy Policy for Wye — Salesforce Workspace
**Last Updated:** 2026-12-18
**Effective Date:** 2026-12-18

This Privacy Policy explains how **Wye — Salesforce Workspace** ("Wye", "the Extension", "we", "us", or "our") handles your information. Wye is committed to protecting your privacy while you connect Salesforce Orgs, work with Salesforce data and APIs, and investigate effective access.
本隐私政策解释了 **Wye — Salesforce Workspace**（以下简称“Wye”或“本扩展”）如何处理您的信息。Wye 致力于保护您的隐私，让您能够在连接 Salesforce Org、操作 Salesforce 数据与 API、调查有效访问权限时安心使用。

---

## 1. Information We Collect and Access
**1. 我们收集和访问的信息**

### 1.1 Salesforce Authentication Data
**Salesforce 身份验证数据**
Wye uses the **OAuth 2.0 PKCE (Proof Key for Code Exchange)** flow to authenticate you securely via Salesforce. We do not collect, see, or store your Salesforce username or password. 
Wye 使用 **OAuth 2.0 PKCE** 标准流程通过 Salesforce 进行安全身份验证。我们绝不会收集、查看或存储您的 Salesforce 用户名或密码。

We temporarily receive an **Access Token** and a **Refresh Token** to make API calls on your behalf. These tokens are stored securely in your browser's local extension storage (`chrome.storage.local`) on your device. Tokens are never transmitted to any external server controlled by us, and they are exempt from the cache expiry described in section 4: they remain until you disconnect the Org, revoke Wye, or uninstall the Extension.
我们会临时接收 **Access Token**（访问令牌）和 **Refresh Token**（刷新令牌）以代表您发起 API 调用。这些令牌安全地存储在您设备本地的浏览器扩展存储（`chrome.storage.local`）中，绝不会被传输到我们控制的任何外部服务器。令牌不受第 4 节所述缓存过期策略约束：它们会一直保留，直到您断开该 Org、撤销 Wye 授权或卸载扩展。

### 1.1a Salesforce Session Cookie
**Salesforce 会话 Cookie**
When you use the sidebar on a Salesforce page, Wye reads the `sid` session cookie for that same Org (permission: `cookies`, domain `salesforce.com`) so it can reuse the session you are already signed in with instead of asking you to authorize again. The cookie value is used only to call that Org's API from your own browser tab and is never transmitted to us.
当您在 Salesforce 页面中使用侧边栏时，Wye 会读取同一 Org 的 `sid` 会话 Cookie（权限项 `cookies`，域名 `salesforce.com`），以复用您已登录的会话，避免重复授权。该 Cookie 的值仅用于在您自己的浏览器标签页内调用该 Org 的 API，绝不会被发送给我们。

### 1.2 Salesforce Metadata & Permission Data
**Salesforce 元数据与权限数据**
To provide its 2.0 features, Wye sends user-authorized requests directly to Salesforce for the selected Org. Depending on the feature, this includes SOQL and REST requests, Bulk API 2.0 jobs, metadata and Describe information, permission-provider records, object and field permissions, and supported record-sharing context. The connected Salesforce user's permissions and Salesforce policies remain authoritative.

为提供 2.0 功能，Wye 会针对用户选定的 Org，直接向 Salesforce 发送经用户授权的请求。根据所使用的功能，请求可能涉及 SOQL 和 REST、Bulk API 2.0 作业、Metadata 与 Describe 信息、权限 Provider 记录、对象与字段权限，以及当前支持范围内的记录共享上下文。已连接 Salesforce 用户的权限及 Salesforce 自身策略始终有效。
为了提供核心功能（用户权限分析、资源暴露、记录暴露等），Wye 通过官方 API 从您的 Salesforce 组织获取元数据（如配置文件、权限集、对象/字段权限）以及记录共享信息。

**Data Processing:** Wye performs its feature logic and analysis in your browser and does not operate a Wye backend for Salesforce content. Requests and the data required to fulfill them are sent directly between your browser and the Salesforce Org you selected. Salesforce responses and working data are cached only in your browser's extension storage and memory, as described in section 4. Wye does not upload Salesforce content to servers operated by Wye.
**数据处理原则：** Wye 在浏览器中执行功能逻辑与分析，不为 Salesforce 内容运营 Wye 后端。请求及完成请求所需的数据由浏览器直接发送至您选定的 Salesforce Org。Salesforce 返回的数据和工作数据仅缓存在浏览器扩展存储与内存中，详见第 4 节。Wye 不会将 Salesforce 内容上传至 Wye 运营的服务器。

---

## 2. How We Use Your Information
**2. 我们如何使用您的信息**

We use accessed data only to provide the feature requested by the user, including:
- Salesforce authentication and Org connection management.
- SOQL, REST and Bulk API 2.0 operations initiated by the user.
- Metadata search and Show API Name on supported Salesforce record pages.
- Permission Analysis, result presentation and audit exports.
- Local runtime History and user-requested Debug Log cleanup.

我们仅将访问的数据用于提供用户主动使用的功能，包括：
- Salesforce 身份验证与 Org 连接管理。
- 用户发起的 SOQL、REST 和 Bulk API 2.0 操作。
- Metadata Search，以及在受支持的 Salesforce 记录页面显示 Show API Name。
- Permission Analysis、结果呈现和审计导出。
- 本地运行时 History，以及用户主动执行的 Debug Log 清理。

**Limited Use Commitment:** Wye's use of data obtained from Salesforce APIs strictly adheres to the [Chrome Web Store User Data Policy](https://developer.chrome.com/docs/webstore/program-policies/user-data-faq), including the **Limited Use** requirements. Your data is only used to provide the visible features of the Extension and is never used for advertising, profiling, or sold to third parties.
**有限使用承诺：** Wye 对从 Salesforce API 获取的数据的使用严格遵守 Chrome 应用商店的用户数据政策，包括**有限使用 (Limited Use)** 要求。您的数据仅用于提供本扩展的可见功能，绝不用于广告、用户画像分析或出售给第三方。

---

## 3. Network Access & Data Sharing
**3. 网络访问与数据共享**

We do not sell Salesforce content or share it with advertisers or unrelated third parties. To fulfill a feature you request, your browser sends requests directly to the Salesforce Org you select; Salesforce processes those requests under its own terms and policies.
我们不会出售 Salesforce 内容，也不会将其提供给广告商或无关第三方。为完成您主动使用的功能，浏览器会直接向您选定的 Salesforce Org 发送请求；Salesforce 按其自身条款和政策处理这些请求。

To provide these features, the Extension communicates directly with Salesforce domains for authentication and user-requested Org operations, including data, REST, Bulk API and metadata requests:
为提供这些功能，扩展会直接与 Salesforce 域名通信，以完成身份验证和用户主动发起的 Org 操作，包括数据、REST、Bulk API 与 Metadata 请求：
- `https://*.salesforce.com/*`
- `https://*.force.com/*`

---

## 4. Data Retention
**4. 数据保留**

**Local Cache:** Salesforce API responses (metadata, describe responses, permission and query results) are cached in your browser's extension storage (`chrome.storage.local`), separated per Org host. Each entry expires after **24 hours by default**; expired entries are ignored on read and overwritten on the next request. During an analysis session the data is also held in browser memory and discarded when the side panel closes.
**本地缓存：** Salesforce API 响应（元数据、describe 响应、权限与查询结果）会缓存到您浏览器的扩展存储（`chrome.storage.local`）中，并按 Org 主机名隔离。每条缓存**默认 24 小时后过期**，过期条目在读取时被忽略，并在下一次请求时被覆盖。分析会话期间数据同时存在于浏览器内存，侧边栏关闭即释放。

**Clearing:** Disconnecting an Org inside Wye removes its tokens and cached responses. Clearing the extension's storage or uninstalling the Extension removes everything Chrome holds for Wye.
**清除方式：** 在 Wye 中断开某个 Org 会删除其令牌与缓存响应。清除扩展存储或卸载扩展会删除 Chrome 为 Wye 保存的全部内容。

**Zero Server Storage:** Because there is no backend, no database exists to store your organizational data or permission structures.
**零服务器存储：** 由于没有后端，不存在任何数据库来存储您的组织数据或权限结构。

---

## 5. Security
**5. 安全性**

We implement industry-standard security measures:
- **OAuth 2.0 PKCE:** Prevents authorization code interception attacks.
- **No Wye-hosted Salesforce data backend:** Wye does not upload Salesforce content to Wye-operated servers.
- **Local processing and storage:** Feature logic runs in the browser; local cache and OAuth storage remain in the browser extension environment.

我们实施以下安全措施：
- **OAuth 2.0 PKCE：** 降低授权码被截获的风险。
- **不设 Wye Salesforce 数据后端：** Wye 不会将 Salesforce 内容上传至 Wye 运营的服务器。
- **本地处理与存储：** 功能逻辑在浏览器中运行；本地缓存和 OAuth 存储保留在浏览器扩展环境中。

---

## 6. Your Control and Data Subject Rights
**6. 您的控制权与数据主体权利**

**Revoking Access:** You can revoke Wye's access to your Salesforce Org at any time. To do so, log into Salesforce, go to **Setup** > **Connected Apps OAuth Usage**, and click "Revoke" next to Wye. Alternatively, you can uninstall the Extension.
**撤销访问权：** 您可以随时撤销 Wye 对您的 Salesforce 组织的访问权限。请登录 Salesforce，前往**设置 (Setup)** > **连接的应用程序 OAuth 使用情况 (Connected Apps OAuth Usage)**，在 Wye 旁边点击“撤销 (Revoke)”。或者，您也可以直接卸载本扩展。

**GDPR & Data Subject Rights:** Wye does not receive Salesforce content on a Wye-operated backend. The Salesforce Org administrator and the organization using the Extension remain responsible for their Salesforce data, access configuration and legal basis for processing. If you have questions about Wye's handling of information or wish to contact the developer, use the contact details below.
**GDPR 与数据主体权利：** Wye 不会通过 Wye 运营的后端接收 Salesforce 内容。使用本扩展的组织及其 Salesforce Org 管理员仍需负责 Salesforce 数据、访问配置及相关处理的合法依据。如需了解 Wye 如何处理信息或联系开发者，请使用下方联系方式。

---

## 7. Changes to This Privacy Policy
**7. 隐私政策的变更**

We may update this Privacy Policy from time to time. We will notify you of any changes by updating the "Last Updated" date at the top of this document.
我们可能会不时更新本隐私政策。我们将通过更新本文档顶部的“最后更新”日期来通知您任何变更。

---

## 8. Contact Us
**8. 联系我们**

If you have any questions, concerns, or feedback regarding this Privacy Policy or the Extension, please contact the developer at:
如果您对本隐私政策或本扩展有任何疑问、疑虑或反馈，请通过以下方式联系开发者：

**Email:** [yxeysy@gmail.com]
