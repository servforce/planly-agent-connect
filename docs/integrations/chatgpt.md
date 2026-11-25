# ChatGPT 接入

## 桌面插件

1. 在 ChatGPT 桌面端的插件目录中搜索 **Planly**，打开插件详情并启用。找不到插件时，告知用户需要工作区管理员确认插件的可用范围。[打开 ChatGPT 插件目录](https://chatgpt.com/plugins)
2. 选择插件内置的 `planly` MCP 连接。若出现 **Authenticate**，由用户完成 Planly 登录授权。
3. 在启用了该插件的会话中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。[桌面插件适用范围](https://learn.chatgpt.com/docs/enterprise/plugin-management#desktop-only-plugins)

## 网页端连接

使用工作区的 Planly 远程 MCP 连接。工作区已有此连接时，直接执行第 3 步。

1. 由有配置权限的人员打开 ChatGPT 插件目录，点击 **＋ → Add custom MCP server**。选择 **Server URL** 并填入 `https://app.planly.cn/mcp`。[Planly 端点配置](../../skills/planly-integrated-planning-assistant/config/system-endpoint.json)
2. 选择 **OAuth** 和 **User-Defined OAuth Client**，核对平台显示的 Callback URL 已为 ChatGPT 网页端登记。在平台配置页填写该客户端的 Client ID 和配套 Secret。Token endpoint auth method 选 `client_secret_post`，申请 `gateway:mcp` 和 `offline_access`，保存并启用连接。[OpenAI 远程 MCP 连接说明](https://developers.openai.com/plugins/deploy/connect-chatgpt)
3. 在新会话输入 `@`，选中工作区的 Planly 连接。由用户登录授权后，在该连接中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。
