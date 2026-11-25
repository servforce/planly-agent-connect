# ChatGPT 接入

## 桌面插件

1. 在 ChatGPT 桌面端的插件目录中搜索 **Planly**，打开插件详情并启用。找不到插件时，告知用户需要工作区管理员确认插件的可用范围。[打开 ChatGPT 插件目录](https://chatgpt.com/plugins)
2. 选择插件内置的 `planly` MCP 连接。若出现 **Authenticate**，由用户完成 Planly 登录授权。
3. 在启用了该插件的会话中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。[桌面插件适用范围](https://learn.chatgpt.com/docs/enterprise/plugin-management#desktop-only-plugins)

## 网页端连接

当前会话已经有可用的 Planly 连接时，直接[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。

1. 打开 ChatGPT 侧栏的 **Plugins**，搜索 **Planly**。工作区提供的插件可以在以工作区命名的页签找到。[打开插件目录](https://chatgpt.com/plugins)
2. 打开支持网页端的 Planly 条目，在详情页点 **＋** 安装。已安装时沿用现有插件。标有 **Desktop only** 的条目只能在桌面端安装使用。如果当前账号找不到支持网页端的条目，请工作区管理员确认是否已开放 Planly 网页连接。[OpenAI 插件使用说明](https://learn.chatgpt.com/docs/plugins#use-and-install-plugins)
3. 按提示登录 Planly 并完成 OAuth 授权。在新会话输入 `@` 选中 Planly，然后[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。

### 工作区管理员配置网页连接

工作区需要自行提供 Planly 插件时，由有配置权限的人员完成以下操作。

1. 打开 Plugins，选择 **＋ → Add custom MCP server**，在 **Server URL** 中填写 `https://app.planly.cn/mcp`。[Planly 端点配置](../../skills/planly-integrated-planning-assistant/config/system-endpoint.json)
2. 选择 **OAuth** 和 **User-Defined OAuth Client**，核对页面显示的 Callback URL 已为 ChatGPT 网页端登记。在平台配置页填写该客户端的 Client ID 和配套 Secret。Token endpoint auth method 选 `client_secret_post`，申请 `gateway:mcp` 和 `offline_access`。[OpenAI 远程 MCP 连接说明](https://developers.openai.com/plugins/deploy/connect-chatgpt)
3. 测试连接后，由工作区管理员或所有者发布该插件并向目标成员开放。成员随后可从 Plugins 目录安装。[OpenAI 工作区发布说明](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)
