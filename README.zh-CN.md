# Planly Integrated Planning Assistant 接入指南

[English](README.md) · **简体中文**

Planly 为现场派工、路线规划和排程提供求解服务。本指南供 Agent 将当前客户端接入 Planly Gateway，并查询用户账号可用的求解能力。

## 发起接入

在要接入的客户端中发送下面的提示词。本地使用时先在 Agent 工作区打开本仓库。仓库公开发布到 GitHub 后，也可以把同一段提示词转发到其他客户端。

```text
请按本地 planly-integrated-planning-assistant 仓库的 README.zh-CN.md 或下方 GitHub 入口的说明，把当前客户端接入 Planly。需要我点击或登录授权时，请指明入口。最后做一次只读查询，告诉我账号有哪些可用的求解能力。
https://github.com/servforce/planly-integrated-planning-assistant/blob/main/README.md
```

如果你是收到这段提示词的 Agent，请直接从[检查当前环境](#检查当前环境)开始执行。

## 检查当前环境

1. 确认当前客户端及其运行方式，例如桌面端、网页端、CLI 或 IDE。查看当前工作区已启用的 Skill、插件和 MCP 连接。
2. 使用平台原生接入时，确认连接由 Planly 插件、应用或连接器提供。使用独立 Skill 时，分别检查 `planly-solver` 是否已加载，以及 MCP 连接是否指向[随包配置](skills/planly-solver/config/system-endpoint.json)中的 Gateway 地址。
3. 复用匹配的配置。所需组件已齐备时直接[验证连接](#验证连接)。有缺项时按下表选择手册并补齐。若配置冲突或无法确定应使用哪条连接，先请用户确认该项，再修改配置。

## 选择接入方式

按当前客户端选择手册。未单列的客户端满足通用条件时，走默认的 Skill + MCP 路线。如果没有适用路线，向用户说明具体缺少哪项能力。

| 适用客户端或条件 | Agent 执行的动作 | 操作手册 |
| --- | --- | --- |
| 通用 Agent，支持 Skill、远程 HTTP MCP 和匹配的 OAuth 客户端 | 安装完整的 [planly-solver Skill](skills/planly-solver/) 并登记远程 MCP。安装器需要 GitHub 地址时，使用[固定版本 v1.3.13 的目录](https://github.com/servforce/planly-plugin/tree/v1.3.13/plugins/planly/skills/planly-solver)。 | [通用接入](docs/integrations/generic.md) |
| Codex CLI 或 IDE | 已安装 Planly Plugin 时使用其自带连接。独立安装 Skill 时使用随包的 Codex 脚本补齐配置。 | [Codex](docs/integrations/codex.md) |
| 支持插件的 ChatGPT 桌面端 | 启用当前工作区可用的 Planly 插件，使用插件自带连接。 | [桌面插件](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT 网页端 | 选择工作区的 Planly 连接。需要新增时，引导有配置权限的人员打开自定义 MCP 设置。 | [网页端连接](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | 使用已发布的 **Planly 规划助理**连接器。如果 Buddy 应用已正式向当前账号开放，可打开应用并使用其内置连接器。 | [WorkBuddy](docs/integrations/workbuddy.md) |

直接完成客户端允许执行的步骤。需要用户点击或 OAuth 授权时，给出当前客户端的具体按钮或菜单。由用户在客户端打开的授权窗口中登录并同意，完成后继续验证。

## 验证连接

在 Planly 连接的工具目录中找到 `gateway.image_versions.list_available` 对应的工具。使用客户端显示的完整工具名（含前缀）发起只读调用，根据返回结果确认账号的访问情况。

- **返回可用版本。** 告知用户已接通，并列出账号可用的求解能力。
- **成功返回空列表。** 告知用户「已连接，当前账号暂无可用的求解能力」。
- **未取得成功响应。** 工具未加载或调用失败时，说明卡在哪一步，并给出平台手册中的下一步操作。若用户取消授权，本次尝试到此结束。

完成只读查询后，结束接入流程。创建求解任务需要用户另行确认。

[仓库维护说明](CONTRIBUTING.md)
