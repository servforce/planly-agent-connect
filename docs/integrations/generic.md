# 通用接入

适用于能够加载 Agent Skill、注册远程 MCP 服务并发起 OAuth 登录的客户端。使用有权通过 MCP 访问 Planly 的账号，在当前客户端登记连接并完成授权。随包的 `configure_codex_gateway_mcp.py` 专用于 [Codex](codex.md)。

## 安装 Skill

1. 使用本仓库的[独立 Skill 1.3.15 完整目录](https://github.com/servforce/planly-agent-connect/tree/7d2baf9706098bf19543741162b4543695396554/skills/planly-integrated-planning-assistant)。若客户端从本地加载文件，检出链接中的提交，将整个 `skills/planly-integrated-planning-assistant/` 安装到客户端的技能目录。
2. 保留 `SKILL.md`、`VERSION`、`config/`、`scripts/`、`agents/` 和 `references/`。确认客户端能发现 `planly-integrated-planning-assistant`。
3. 已有安装时，先核对来源和 `VERSION`。同源、名称一致且版本相同或更新时直接复用。更新旧版或从 `planly-solver` 迁移时，保留已有的 Planly 连接。若来源或连接冲突，请用户确认要使用哪一项。

## 接入 Planly

1. 检查客户端已有的 Planly 连接。确实缺少时，从已安装 Skill 的 `config/system-endpoint.json` 读取 `origin` 和 `mcp_path`，拼接为远程 MCP URL。在客户端的 **Streamable HTTP** 连接入口登记该地址。当前规范 URL 和 OAuth resource 均为 `https://app.planly.cn/mcp`。
2. 选择宿主原生 **OAuth**，使用与这个客户端和回调匹配的 OAuth 登记。支持预注册公开客户端、loopback 回调、PKCE 与 resource 的本地宿主可使用已安装 Skill 的 `config/oauth-client.json`，申请 `gateway:mcp` 和 `offline_access`。使用云端回调的宿主需要与自身登记匹配的客户端参数。缺少受支持的登记或配置入口时，向用户说明具体缺项。
3. 由宿主发起授权，用户在打开的登录页确认。凭据由宿主管理。Agent 无法打开设置时，给出该客户端可见的菜单或按钮，用户操作后继续。
4. 按宿主提示刷新工具，在当前连接中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。重试时沿用该连接。若用户取消授权，结束本次接入。
