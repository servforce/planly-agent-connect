# 接入 Planly 规划助理

Planly 是一个面向 AI 智能体的智能规划平台，专注于运用运筹学解决企业业务中的资源分配、任务指派、路径选择、排序与时间安排等规划问题。

本指南介绍如何在智能体中接入 Planly。

## 安装 Skill

先检查是否已安装 `planly-integrated-planning-assistant`。

- 尚未安装时，从本仓库 `main` 分支安装[完整的 Skill 目录](https://github.com/servforce/planly-agent-connect/tree/main/skills/planly-integrated-planning-assistant)。
- 已从本仓库安装时，内容一致即可沿用，有更新则同步完整目录。
- 已有同名 Skill，但来源不同或无法确认时，请用户确认使用哪一份。

安装或更新后，按需重新加载，并确认会话中可以使用 Planly Skill。

## 配置 Planly MCP 连接

### 复用或新建 MCP 连接

若目标账号已有指向下列地址的连接，可直接[验证连接](#验证连接)。新建时使用 Streamable HTTP，按当前客户端的格式配置服务地址，并关联预注册的 OAuth 应用。如需授权，请用户按提示完成。

```json
{
  "mcpServers": {
    "planly": {
      "type": "http",
      "url": "https://app.planly.cn/mcp"
    }
  }
}
```

**预注册 OAuth 参数**

| 参数 | 值 |
| --- | --- |
| 资源地址（`resource`） | `https://app.planly.cn/mcp` |
| 授权范围（`scope`） | `gateway:mcp`、`offline_access` |
| 客户端 ID（`client_id`） | `w2l1utjyy8hojfclwn5lh` |
| 回调地址（`redirect_uri`） | `http://127.0.0.1/callback` |

表中的客户端 ID 和回调地址配套用于采用 PKCE 的本地连接。使用其他回调地址时，请填写与实际回调地址匹配的预注册参数。

## 验证连接

查询 Planly 账号的可用积分。查到余额（包括 0）就表示连接成功。
