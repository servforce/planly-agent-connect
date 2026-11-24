# 通用接入

适用于能够加载 Agent Skill、注册远程 MCP 服务并发起 OAuth 登录的客户端。使用有权通过 MCP 访问 Planly 的账号，在当前客户端登记连接并完成授权。随包的 `configure_codex_gateway_mcp.py` 专用于 [Codex](codex.md)。

## 安装 Skill

1. 在客户端的 Skill 安装入口使用[指向完整 Skill 目录的 GitHub 固定链接](https://github.com/servforce/planly-agent-connect/tree/b0108686df7b006528eb8e07f425a0ea7d6baace/skills/planly-integrated-planning-assistant)。如果客户端通过本地目录加载 Skill，克隆本仓库并选择 [planly-integrated-planning-assistant 目录](../../skills/planly-integrated-planning-assistant/)。
2. 保留目录中的 `SKILL.md`、公开配置、脚本、`agents/` 和 `references/`。在客户端的已安装技能中确认能找到 `planly-integrated-planning-assistant`。
3. 已有同名 Skill 时检查来源与版本。来源一致且版本合适时直接使用。从旧的独立 Skill `planly-solver` 迁移时，选用新名称，并复用已经验证的 Planly 连接。来源或现有连接冲突时，请用户选择要使用的那一项，再修改配置。

## 接入 Planly

1. 检查客户端已有的 Planly 连接。确实缺少时，从随包端点配置读取 `origin` 和 `mcp_path`，拼接为远程 MCP URL。在客户端的 **Streamable HTTP** 连接入口登记该地址。当前规范 URL 和 OAuth resource 均为 `https://app.planly.cn/mcp`。[公开端点配置](../../skills/planly-integrated-planning-assistant/config/system-endpoint.json)
2. 选择宿主原生 **OAuth**，使用与这个客户端和回调匹配的 OAuth 登记。支持预注册公开客户端、loopback 回调、PKCE 与 resource 的本地宿主可使用随包的公开参数，申请 `gateway:mcp` 和 `offline_access`。使用云端回调的宿主需要与自身登记匹配的客户端参数。缺少受支持的登记或配置入口时，向用户说明具体缺项。[本地公开客户端配置](../../skills/planly-integrated-planning-assistant/config/oauth-client.json)
3. 由宿主发起授权，用户在打开的登录页确认。凭据由宿主管理。Agent 无法打开设置时，给出该客户端可见的菜单或按钮，用户操作后继续。
4. 按宿主提示刷新工具并执行[只读验证](../../README.zh-CN.md#验证连接)。重试时沿用当前连接。若用户取消授权，等待用户再次发起。
