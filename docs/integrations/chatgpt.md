# ChatGPT 接入

在 ChatGPT 插件目录中查找 **Planly**，按当前工作区实际展示的安装或启用入口操作。账号能否使用某个插件取决于客户端支持和工作区分配。[打开 ChatGPT 插件目录](https://chatgpt.com/plugins)

## 桌面插件

1. 在支持插件的桌面客户端中打开 Planly 插件详情，安装或启用插件。已经安装时打开现有插件。
2. 选择插件自带的 `planly` MCP 连接。若出现 **Authenticate**，由用户完成 Planly 登录授权。
3. 在选中该插件的会话里完成[只读验证](../../README.zh-CN.md#验证连接)。目录里找不到插件时，检查当前工作区是否已向该账号开放。通过 GitHub marketplace 使用桌面插件的用户可查看[已有桌面分发说明](https://github.com/servforce/planly-plugin)。

## 网页端连接

1. 优先使用当前工作区提供的 Planly 连接。在新会话的工具菜单或 `@` 选择器中选中它，按提示登录，再完成[只读验证](../../README.zh-CN.md#验证连接)。
2. 如果工作区还需要配置连接，由具备权限的人员进入插件目录，通过加号添加自定义 MCP Server，选择 **Server URL** 并填入 `https://app.planly.cn/mcp`。该地址来自 [Planly 公开配置](../../skills/planly-integrated-planning-assistant/config/system-endpoint.json)。
3. 选择 **OAuth** 和 **User-Defined OAuth Client**。使用专为 ChatGPT 网页端登记的 Client ID 与配套 Secret，核对平台给出的 Callback URL 已登记。Token endpoint auth method 为 `client_secret_post`，申请 `gateway:mcp` 和 `offline_access`。由获准人员在平台配置页填写受控凭据，普通用户只需在已有连接上登录。
4. 配置者保存并启用连接后，回到第一步，让使用者在自己的账号下验证。桌面 GitHub 包适用于支持其 MCP 清单的桌面宿主，网页端的远程 MCP 提供工具连接。[OpenAI 远程 MCP 说明](https://developers.openai.com/plugins/deploy/connect-chatgpt) · [桌面插件适用范围](https://learn.chatgpt.com/docs/enterprise/plugin-management#desktop-only-plugins)
