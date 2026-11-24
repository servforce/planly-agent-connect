# 通用接入

适用于能够加载 Agent Skill、注册远程 MCP 服务并发起 OAuth 登录的客户端。使用有权通过 MCP 访问 Planly 的账号，在当前客户端登记连接并完成授权。随包的 `configure_codex_gateway_mcp.py` 专用于 [Codex](codex.md)。

## 安装 Skill

1. 从 [GitHub 安装 Planly Skill 1.3.14](https://github.com/servforce/planly-agent-connect/tree/031964415b7bca75d80130a8fbb36da581b313a0/skills/planly-integrated-planning-assistant)。通过本地目录加载时，克隆本仓库，检出链接中的提交，再选择 [planly-integrated-planning-assistant 目录](../../skills/planly-integrated-planning-assistant/)。
2. 保留目录中的 `SKILL.md`、公开配置、脚本、`agents/` 和 `references/`。在客户端的已安装技能中确认能找到 `planly-integrated-planning-assistant`。
3. 已有安装时，核对来源与 Skill 目录中的 `VERSION`。同源且支持积分验证的版本可直接复用。更新旧版或从独立 Skill `planly-solver` 迁移时，保留已有的 Planly 连接。来源或连接冲突时，先请用户确认要使用的那一项。

## 接入 Planly

1. 检查客户端已有的 Planly 连接。确实缺少时，从随包端点配置读取 `origin` 和 `mcp_path`，拼接为远程 MCP URL。在客户端的 **Streamable HTTP** 连接入口登记该地址。当前规范 URL 和 OAuth resource 均为 `https://app.planly.cn/mcp`。[公开端点配置](../../skills/planly-integrated-planning-assistant/config/system-endpoint.json)
2. 选择宿主原生 **OAuth**，使用与这个客户端和回调匹配的 OAuth 登记。支持预注册公开客户端、loopback 回调、PKCE 与 resource 的本地宿主可使用随包的公开参数，申请 `gateway:mcp` 和 `offline_access`。使用云端回调的宿主需要与自身登记匹配的客户端参数。缺少受支持的登记或配置入口时，向用户说明具体缺项。[本地公开客户端配置](../../skills/planly-integrated-planning-assistant/config/oauth-client.json)
3. 由宿主发起授权，用户在打开的登录页确认。凭据由宿主管理。Agent 无法打开设置时，给出该客户端可见的菜单或按钮，用户操作后继续。
4. 按宿主提示刷新工具，在当前连接中[查询积分验证接入](../../README.zh-CN.md#验证连接)。重试时沿用该连接。若用户取消授权，结束本次接入。
