# Planly Integrated Planning Assistant

**English** · [简体中文](README.zh-CN.md)

Planly provides solvers for field service dispatch, route planning, and scheduling. Use this guide to connect the current client to Planly Gateway and check which solvers the user's account can access.

## Start setup

Send this prompt in the client you want to connect. For local use, open the repository in the agent's workspace first. Once the repository is public on GitHub, you can share the same prompt outside that workspace.

```text
Connect this client to Planly using the README in the local planly-integrated-planning-assistant checkout or at the GitHub address below. If I need to click or sign in, show me where. Finish with a read-only check and tell me which solvers my account can use.
https://github.com/servforce/planly-integrated-planning-assistant/blob/main/README.md
```

If you are the agent that received this prompt, start at [Inspect the current client](#inspect-the-current-client).

## Inspect the current client

1. Identify the client and how it is running, such as a desktop app, web app, CLI, or IDE. Check which Skills, plugins, and MCP connections are already enabled in this workspace.
2. For a platform integration, identify the connection supplied by the Planly plugin, app, or connector. For standalone setup, check whether the `planly-integrated-planning-assistant` Skill is loaded. Separately, check the registered MCP server URL against the [packaged Gateway endpoint](skills/planly-integrated-planning-assistant/config/system-endpoint.json).
3. Reuse matching components. If everything for this route is present, go straight to [Verify the connection](#verify-the-connection). If something is missing, follow the matching guide below. If a configuration conflicts or you cannot identify the intended connection, clarify that point with the user before changing it.

## Choose a setup guide

Use the guide for the current client. For other clients, use the default Skill + MCP route if they meet its requirements. If no route fits, tell the user which capability is missing.

| Client or capability | Action | Guide (in Chinese) |
| --- | --- | --- |
| General client with Skill support, remote HTTP MCP, and compatible OAuth | Install the complete [planly-integrated-planning-assistant Skill](skills/planly-integrated-planning-assistant/) and register the remote MCP connection. If the installer requires a GitHub URL, use this directory at a published commit of this repository. | [Standalone setup](docs/integrations/generic.md) |
| Codex CLI or IDE | Use the installed Planly Plugin's connection if present. For a standalone Skill, use the bundled Codex script to add missing configuration. | [Codex](docs/integrations/codex.md) |
| ChatGPT desktop with plugin support | Enable the Planly plugin available to the workspace and use its bundled connection. | [Desktop plugin](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT web | Select the workspace's Planly connection. If one is needed, direct someone with setup permission to the custom MCP settings. | [Web connection](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | Use the published **Planly Planning Assistant** connector. If the Buddy app has been released to this account, open it and use its built-in connector. | [WorkBuddy](docs/integrations/workbuddy.md) |

Complete the steps the client allows. When a step requires a user click or OAuth consent, give the exact button or menu for that client. The user signs in and grants access in the client's authorization window. Resume the check when they finish.

## Verify the connection

In the Planly connection's tool catalog, find the tool corresponding to `gateway.image_versions.list_available`. Call it using the full name shown by the client, including any prefix. Use its response to verify access.

- **Solver versions returned.** Report that the account is connected and list the available solvers.
- **Successful empty list.** Report “Connected. Your account currently has no available solvers.”
- **No successful response.** If a tool is missing or the call fails, identify the step and give the next action from the client's guide. If the user canceled authorization, end the attempt there.

Setup ends with this read-only check. Creating a solve job requires separate user confirmation.

[Maintainer notes](CONTRIBUTING.md)
