# Connect your agent to Planly

**English** · [简体中文](README.zh-CN.md)

Use this guide to connect the agent in the current conversation to Planly and verify access with the account’s credit balance.

## Start setup

Send this prompt to the agent you want to connect.

```text
Planly provides solvers for field service dispatch, route planning, and scheduling.
Identify my agent platform, follow this guide to connect it to Planly, and tell me how many Planly credits I have available.
https://github.com/servforce/planly-agent-connect/blob/main/README.md
```

## Inspect the current client

Identify the **agent platform** hosting this conversation and the **client** it is running in. Use the app or site name, CLI identity, or IDE extension name shown by the host. For example, the Codex extension in VS Code is **Codex / IDE extension**. If the platform is unclear, or you still need the client type to choose a route, ask only for that missing detail.

## Choose a setup guide

Match the platform and client to one row. If no dedicated row matches, use general Skill + MCP setup only when the client meets the requirements in the last row. Otherwise, tell the user which capability is missing.

| Agent platform | Client | Recommended setup | Guide (in Chinese) |
| --- | --- | --- | --- |
| ChatGPT | Desktop app | Enable the Planly plugin in the plugin directory and use its built-in connection. | [Desktop plugin](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT | Web | Use the workspace’s Planly remote MCP connection with OAuth. | [Web connection](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | Desktop app | Open the **Planly Planning Assistant** Buddy app and use its built-in connector. | [Buddy app](docs/integrations/workbuddy.md) |
| Codex | Local CLI or IDE extension | Install the standalone Planly Skill and configure MCP with its bundled Codex script. | [Codex](docs/integrations/codex.md) |
| Other platform or client | Supports Skills, Streamable HTTP MCP, and compatible OAuth | Install the standalone Planly Skill and register its MCP endpoint in the client. | [General setup](docs/integrations/generic.md) |

Reuse components already installed for the selected route. For a plugin or app, confirm that the connection belongs to Planly. For a standalone installation, check that `planly-integrated-planning-assistant` is loaded and that the MCP URL matches the [Skill configuration](skills/planly-integrated-planning-assistant/config/system-endpoint.json). If everything is in place, go straight to verification.

Follow the selected guide for any missing steps. If several connections could belong to the intended account, confirm which one to use. When the user needs to click or authorize access, give the exact menu or button. If the required entry is unavailable, report which entry or permission is missing.

## Verify the connection

In the selected Planly connection, find `gateway.credits.get_me` and call it with `{}` using the full tool name shown by the client.

- If the call succeeds and returns a numeric `available_credits`, confirm that Planly is connected and report that balance. Zero is a successful result.
- If the tool is missing, the call fails, or the response omits the balance, report that verification is incomplete and give the next step for this connection. If the user cancels authorization, stop.

Setup ends with the balance check. Creating a solve job requires a separate request and confirmation.

[Maintainer notes](CONTRIBUTING.md)
