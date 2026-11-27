# Codex 接入

本地 Codex CLI 和 IDE 扩展使用独立 Skill + MCP。若已加载本仓库的最新版 Skill，且当前工程已有配套 MCP 连接，沿用该连接完成必要的授权并[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。需要安装、更新或配置连接时按以下步骤操作。

## 安装独立 Skill

1. 按[通用安装说明](generic.md#安装-skill)在 Codex 技能目录安装或更新完整的 `planly-integrated-planning-assistant`，例如 `~/.agents/skills/planly-integrated-planning-assistant/`。确认当前会话已加载该 Skill。
2. 在已安装 Skill 的 `scripts/` 目录运行 `python3 configure_codex_gateway_mcp.py status --project-root <工程目录>`，检查连接及 OAuth 支持。结果中的 `server_name` 是客户端连接名。新安装使用 `planly`，已有 `gateway` 指向同一 Planly 地址时沿用旧名。
3. 脚本报告支持 OAuth 且状态为 `missing` 或 `oauth_client_missing` 时，用同一脚本的 `apply --project-root <工程目录>` 补齐配置。`configured` 表示可沿用当前配置。两个名称均指向 Planly 时，请用户确认目标连接。连接被禁用、端点冲突或存在项目级覆盖时，说明具体冲突。[配置脚本](../../skills/planly-integrated-planning-assistant/scripts/configure_codex_gateway_mcp.py)
4. 需要授权时，使用脚本返回的 `server_name` 登录。新连接的命令为 `codex mcp login planly --scopes gateway:mcp,offline_access`。若返回 `gateway`，将命令中的连接名换为 `gateway`。在 IDE 中也可点击该连接的 **Authenticate**，由用户完成登录。
5. 按客户端提示刷新工具，然后在该连接中[查询可用积分验证连接](../../README.zh-CN.md#验证连接)。
