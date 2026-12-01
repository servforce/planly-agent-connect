# 将 Planly 接入智能体

Planly 是一项规划求解服务，可以根据业务数据和约束条件生成现场服务派工方案、运输路线或员工排班表。接入后，用户可以在与智能体的对话中提出规划需求、查询任务进度并查看结果。

首次接入时，先在智能体所在的客户端安装本仓库提供的 Planly Skill，让智能体知道如何选择业务场景、准备数据和解释结果。然后在客户端添加指向 Planly 服务的远程 MCP 连接。用户登录 Planly 并授权后，智能体就能使用 Planly 进行规划求解。

## 接入条件

客户端需能加载 Agent Skill，通过 Streamable HTTP 连接远程 MCP 服务，并能使用与其回调地址匹配的 OAuth 配置。缺少任一能力时，向用户说明具体缺项。

如果当前会话已加载本仓库 `main` 分支的最新版 Skill，目标账号已授权连接 `https://app.planly.cn/mcp`，并且当前会话能调用该连接的积分查询工具，直接[验证连接](#验证连接)。否则，按下列步骤补齐缺项。

## 安装 Skill

1. 从本仓库 `main` 分支获取[完整 Skill 目录](https://github.com/servforce/planly-agent-connect/tree/main/skills/planly-integrated-planning-assistant)，将整个 `skills/planly-integrated-planning-assistant/` 安装到客户端的技能目录。

   > 如果已安装同名 Skill，先核对来源。来自本仓库的安装可与上述目录比对，内容一致时直接使用，有更新时同步完整目录。若来源冲突，请用户确认要使用哪一份。

2. 安装后，确认智能体能在当前对话中使用 Planly Skill。如果客户端提示重新加载，按提示操作即可。

## 配置 Planly MCP 连接

1. 在客户端添加远程 MCP 连接，填写以下配置。

   | 配置项 | 值 |
   | --- | --- |
   | 连接名称 | `planly` |
   | 传输方式 | `Streamable HTTP` |
   | 服务地址 | `https://app.planly.cn/mcp` |
   | OAuth `resource`（如需手动填写） | `https://app.planly.cn/mcp` |

   > 如果已有指向该地址且对应目标账号的连接，可以直接沿用，包括名为 `gateway` 的旧连接。更新 Skill 或从旧 Skill `planly-solver` 迁移时也适用。若连接配置冲突或无法确定账号归属，请用户确认要使用哪条连接。

2. 需要配置授权时，选择客户端自带的 **OAuth**。如果本地客户端支持预注册的公开客户端、PKCE 和 `resource`，并能使用下表中的回调地址，可以直接填写这组参数。

   | 参数 | 值 |
   | --- | --- |
   | 客户端 ID（`client_id`） | `w2l1utjyy8hojfclwn5lh` |
   | 回调地址 | `http://127.0.0.1/callback` |
   | 授权范围 | `gateway:mcp`、`offline_access` |

   使用云端回调时，填写与该客户端实际回调地址匹配的 OAuth 登记参数。缺少匹配的登记、配置入口或权限时，向用户说明具体缺项。

3. 连接需要授权时，由宿主发起授权，请用户在打开的 Planly 页面注册或登录并确认授权。凭据由宿主管理。需要用户操作时，给出具体菜单或按钮，待用户完成后继续。若用户取消授权，结束本次接入。
4. 按宿主提示刷新当前连接的工具列表。

## 验证连接

接入时，智能体主动查询当前 Planly 账号的可用积分，并把余额告诉用户。查到余额（包括 0）就表示连接成功。查不到余额时，说明原因，重试时沿用当前连接。
