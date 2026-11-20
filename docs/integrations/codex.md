# Codex 接入

在当前工程的 Codex CLI 或 IDE 中，先检查是否已安装 Planly Plugin。

## 已安装插件

使用插件自带的 `planly` 连接。若其状态要求登录，从该连接的 **Authenticate** 入口授权，再完成[只读验证](../../README.zh-CN.md#验证连接)。插件工具需要刷新时按宿主提示重新加载。插件安装与版本说明见[桌面插件发布仓库](https://github.com/servforce/planly-plugin)。

## 安装独立 Skill

1. 安装完整的 [planly-integrated-planning-assistant](../../skills/planly-integrated-planning-assistant/) 到 Codex 可发现的技能目录，例如当前用户的 `~/.agents/skills/planly-integrated-planning-assistant/`。安装后可在对话中用 `$planly-integrated-planning-assistant` 调用。已有安装或需要固定版本时，参见[通用安装说明](generic.md#安装-skill)。
2. 在确认使用独立 Skill 后，Agent 从已安装 Skill 的 `scripts/` 运行 `configure_codex_gateway_mcp.py status --project-root <工程目录>`，检查当前工程实际生效的用户级 `gateway` 连接和预注册 OAuth 支持。把 `<工程目录>` 替换为用户当前工程的真实路径。
3. 当脚本报告支持 OAuth，且状态为 `missing` 或 `oauth_client_missing` 时，运行同一脚本的 `apply --project-root <工程目录>` 添加缺项。已配置时直接使用。连接被禁用、项目级覆盖或端点冲突时，先向用户说明具体冲突。完整状态和操作见[随包接入参考](../../skills/planly-integrated-planning-assistant/references/gateway-access.md)。
4. 对新配置或明确要求认证的独立连接，由 Agent 在当前工程发起 `codex mcp login gateway --scopes gateway:mcp,offline_access`，用户在浏览器中完成授权。IDE 提供原生 **Authenticate** 时也可使用该连接的按钮。
5. 按客户端提示刷新工具或续接会话，完成[只读验证](../../README.zh-CN.md#验证连接)。
