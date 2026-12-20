# Enterprise deployment | 企业部署

Wye can be distributed to a team through Chrome Enterprise policy, without each user installing it from the store by hand. This page documents the policy payload for administrators who manage Chrome for an organisation.

Wye 可以通过 Chrome 企业策略分发给整个团队，不需要每个用户手动从商店安装。本页给出管理员可用的策略配置。

**Extension ID**

```
ogblpnkmpfnmoefcekdfjgiocjdfdpam
```

**Update URL** (standard Chrome Web Store channel)

```
https://clients2.google.com/service/update2/crx
```

## Force-install (recommended) | 强制安装（推荐）

Users cannot disable or remove the extension. Use this when access analysis is part of a defined team workflow.

用户无法停用或卸载。适用于把访问分析纳入团队既定流程的场景。

### Google Admin console | Google 管理控制台

Admin console → Devices → Chrome → Apps & extensions → Users & browsers → select the organisational unit → **+** → *Add from Chrome Web Store* → search `Wye - Salesforce WorkSpace` → set installation policy to **Force install**.

管理控制台 → 设备 → Chrome → 应用和扩展程序 → 用户和浏览器 → 选择组织部门 → **+** → 从 Chrome 应用商店添加 → 搜索 `Wye - Salesforce WorkSpace` → 安装策略设为 **强制安装**。

### Windows (Group Policy / registry) | Windows（组策略 / 注册表）

Registry path:

```
HKLM\SOFTWARE\Policies\Google\Chrome\ExtensionInstallForcelist
```

Add a string value (name `1`, then `2`, …) with the combined value:

添加字符串值（名称 `1`、`2`……），值为扩展 ID 与更新地址的组合：

```
ogblpnkmpfnmoefcekdfjgiocjdfdpam;https://clients2.google.com/service/update2/crx
```

Equivalent JSON for tooling that consumes policy as a document:

```json
{
  "ExtensionInstallForcelist": [
    "ogblpnkmpfnmoefcekdfjgiocjdfdpam;https://clients2.google.com/service/update2/crx"
  ]
}
```

### macOS (managed preferences) | macOS（受管偏好设置）

Domain `com.google.Chrome`, key `ExtensionInstallForcelist`, array of strings:

域 `com.google.Chrome`，键 `ExtensionInstallForcelist`，字符串数组：

```
ogblpnkmpfnmoefcekdfjgiocjdfdpam;https://clients2.google.com/service/update2/crx
```

## Allow-install but do not force | 允许安装但不强制

If the team should be able to choose, use `ExtensionSettings` instead and leave the installation mode at `normal_installed` (installed, removable) or `force_installed`.

如果希望团队自行决定，改用 `ExtensionSettings`，安装模式设为 `normal_installed`（已安装，可卸载）或 `force_installed`。

```json
{
  "ExtensionSettings": {
    "ogblpnkmpfnmoefcekdfjgiocjdfdpam": {
      "installation_mode": "normal_installed",
      "update_url": "https://clients2.google.com/service/update2/crx"
    }
  }
}
```

## What the extension requests | 扩展请求的权限

Administrators reviewing this before rollout should know exactly what is being granted:

管理员在推送前应确认实际授予的范围：

| Item | Value |
| --- | --- |
| Host permissions | `https://*.salesforce.com/*`, `https://*.force.com/*` |
| API permissions | `cookies`, `storage`, `identity`, `sidePanel` |
| Content scripts | `*.salesforce.com`, `*.force.com` |
| Category | Developer Tools |
| Payment | Free |

No access is requested to any domain outside Salesforce. Review the [Privacy Policy](./Privacy%20Policy.md) for how data is handled.

未请求 Salesforce 之外的任何域名访问权限。数据处理方式见[隐私政策](./Privacy%20Policy.md)。

## Before you roll out | 推送前

1. Verify the policy on one managed device first — policy delivery varies by platform and by management tooling.
2. Confirm the users you are targeting are the ones who debug access or work across orgs; a forced install for users who never open it produces no value and one more thing to uninstall.
3. Note that session handling is per Org: each user authorises their own Orgs, and no Org credential is shared by this deployment.

1. 先在一台受管设备上验证策略是否生效——策略下发方式因平台与管理工具而异。
2. 确认目标用户确实是需要排查访问或跨 Org 工作的人；给从不打开它的人强制安装，只会多一个卸载动作。
3. 会话按 Org 独立授权：每个用户授权自己的 Org，部署本身不共享任何 Org 凭据。

For deployment questions, open an issue: https://github.com/ericann/wye/issues

部署相关问题请开 Issue：https://github.com/ericann/wye/issues
