# Planly Agent 接入

[English](README.md) · **简体中文**

把 Planly 规划助理接入你正在使用的 Agent。支持 Skill 和远程 MCP 的客户端可以安装通用 Skill，通过 Planly Gateway 查询账号可用的求解能力。提供原生插件或应用的平台也可以从自己的市场接入。

## 复制给 Agent

本地使用时先打开这个仓库。仓库公开发布到 GitHub 后，可以直接转发同一段提示词。

```text
请帮我接入 Planly 规划助理。当前工作区已有 planly-agent-connect 时，请读取它的 README.zh-CN.md。也可以打开以下 GitHub 入口，选择「简体中文」。
https://github.com/servforce/planly-agent-connect/blob/main/README.md
按说明为当前客户端选择接入方式，复用已有配置。需要我点击或登录授权时，请给我具体入口。完成后实际查询我的账号有哪些可用的求解能力。本次仅做接入和只读查询。
```

## 选择接入方式

先检查当前客户端及已有的 Planly Skill、插件和连接，核对连接归属。已有可信连接时先做只读查询，并按所选路线补齐缺项。首次接入时，有可用原生入口的平台使用自己的手册，其他满足条件的客户端走通用流程。只有无法判断客户端或连接归属时，才请用户确认。

| 当前客户端 | 接入入口与适用条件 | 操作手册 |
| --- | --- | --- |
| 通用 Agent | 能加载完整 Skill、注册远程 HTTP MCP 并使用匹配的 OAuth 客户端 | [安装独立 Skill 并连接 MCP](docs/integrations/generic.md) |
| Codex CLI / IDE | 独立 Skill 可使用随包配置脚本。已安装 Planly Plugin 时使用插件自带连接 | [Codex](docs/integrations/codex.md) |
| ChatGPT 桌面端 | 在支持插件的客户端使用工作区可见的 Planly 插件 | [桌面插件](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT 网页端 | 选择工作区已启用的 Planly 连接，或由获准配置者接入远程 MCP | [网页端连接](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | 使用已发布的「Planly 规划助理」连接器，Buddy 应用按分发状态开放 | [WorkBuddy](docs/integrations/workbuddy.md) |

## 验证连接

从当前 Planly 连接的工具目录找到 `gateway.image_versions.list_available` 对应的实际工具名，调用它并告诉用户查询结果。宿主可能会给工具名添加前缀。

- 返回列表时，说明已接通并列出账号可用的求解能力。
- 返回合法空列表时，说明「已连接，当前账号暂无可用的求解能力」。
- 工具未加载、授权取消或查询报错时，说明卡在哪一步，并给出该客户端的下一步操作。成功以实际工具返回为准。

此查询仅验证账号访问权限。求解任务由用户另行确认后创建。

## Skill 分发

本仓库提供完整的 [planly-solver](skills/planly-solver/)，当前基于 Planly 已发布的 [v1.3.13](https://github.com/servforce/planly-plugin/tree/v1.3.13/plugins/planly/skills/planly-solver)。市场插件和 Buddy 的启用入口由对应平台手册维护。各平台原始提审包由发布方内部归档。

维护者可在仓库根目录运行 `python3 -m unittest discover -s tests`，在临时目录中验证随包的 Codex 配置脚本。

修改接入提示词、平台入口、验证标准或 Skill 版本时，请在同一次提交中更新中英文 README。
