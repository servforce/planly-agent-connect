# Codex 接入

本地 Codex CLI 和 IDE 扩展使用独立 Skill + MCP。若已加载的 Skill 符合[通用安装说明](generic.md#安装-skill)中的来源与版本要求，且当前工程已有配套 MCP 连接，沿用该连接完成必要的授权并[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。首次安装时按以下步骤操作。

## 安装独立 Skill

1. 按[通用安装说明](generic.md#安装-skill)将固定版本的完整 `planly-integrated-planning-assistant` 目录放入 Codex 技能目录，例如 `~/.agents/skills/planly-integrated-planning-assistant/`。确认当前会话能发现该 Skill。
2. Agent 从已安装 Skill 的 `scripts/` 目录运行 `python3 configure_codex_gateway_mcp.py status --project-root <工程目录>`，检查当前工程实际生效的 `gateway` 连接和预注册 OAuth 支持。将占位符替换为当前工程目录。
3. 脚本报告支持 OAuth 且状态为 `missing` 或 `oauth_client_missing` 时，用同一脚本的 `apply --project-root <工程目录>` 补齐配置。`configured` 表示可沿用当前配置。连接被禁用、端点冲突或存在项目级覆盖时，向用户说明具体冲突。[配置脚本](../../skills/planly-integrated-planning-assistant/scripts/configure_codex_gateway_mcp.py)
4. 连接需要授权时，由 Agent 在当前工程发起 `codex mcp login gateway --scopes gateway:mcp,offline_access`。在提供 **Authenticate** 按钮的 IDE 中，从该连接发起相同授权。用户在宿主打开的页面完成登录。
5. 按客户端提示刷新工具，然后在该连接中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。
