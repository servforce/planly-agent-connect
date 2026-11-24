# 将智能体接入 Planly

[English](README.md) · **简体中文**

本指南供智能体将当前会话接入 Planly，并通过查询当前账号的积分余额验证连接。

## 发起接入

把下面这段提示词发给要接入的智能体。

```text
Planly 为现场派工、路线规划和排程提供求解服务。
请识别我正在使用的智能体平台，按下面的指南接入 Planly，并告诉我账号有多少可用积分。
https://github.com/servforce/planly-agent-connect/blob/main/README.md
```

## 检查当前环境

识别承载当前会话的**智能体平台**和**运行端**。可以从应用名称、网页站点、CLI 名称或 IDE 扩展标识判断。例如，在 VS Code 的 Codex 扩展中，平台是 Codex，运行端是 IDE 扩展。若平台不明，或缺少运行端信息会影响接入方式，只向用户确认缺少的那一项。

## 选择接入方式

按平台和运行端匹配一行，执行对应手册。没有匹配的专用条目时，满足最后一行条件的客户端使用通用 Skill + MCP 接入。条件不满足时，告知用户缺少的能力。

| 智能体平台 | 运行端 | 推荐接入方式 | 操作手册 |
| --- | --- | --- | --- |
| ChatGPT | 桌面端 | 在插件目录启用 Planly 插件，使用插件内置连接。 | [桌面插件](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT | 网页端 | 使用工作区的 Planly 远程 MCP 连接，通过 OAuth 授权。 | [网页端连接](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | 桌面端 | 打开「Planly 规划助理」Buddy 应用，使用应用内置连接器。 | [Buddy 应用](docs/integrations/workbuddy.md) |
| Codex | 本地 CLI、IDE 扩展 | 安装独立 Planly Skill，用随包的 Codex 脚本配置 MCP。 | [Codex](docs/integrations/codex.md) |
| 其他平台或运行端 | 支持 Skill、Streamable HTTP MCP 和兼容 OAuth | 安装独立 Planly Skill，在客户端登记其 MCP 地址。 | [通用接入](docs/integrations/generic.md) |

复用所选方式已有的组件。使用插件或应用时，确认连接属于 Planly。独立安装时，确认 `planly-integrated-planning-assistant` 已加载，并按 [Skill 配置](skills/planly-integrated-planning-assistant/config/system-endpoint.json)核对 MCP 地址。组件齐备时直接验证。

按所选手册补齐缺项。若有多个连接且无法确定目标账号，先向用户确认应使用哪个连接。需要用户点击或授权时，给出具体菜单或按钮。当前工作区没有对应入口时，指出缺少的入口或权限。

## 验证连接

在选定的 Planly 连接中找到 `gateway.credits.get_me`，使用客户端显示的完整工具名，以 `{}` 为参数调用。

- 调用成功且返回数值 `available_credits` 时，告知用户已接入 Planly，并报告可用积分。余额为 0 也表示验证成功。
- 工具不可见、调用失败或响应中缺少余额时，告知用户尚未完成验证，并给出修复当前连接的下一步。用户取消授权时结束本次接入。

本次接入在积分查询后结束。创建求解任务需要用户另行提出并确认。

[仓库维护说明](CONTRIBUTING.md)
