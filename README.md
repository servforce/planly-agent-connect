# Connect your agent to Planly

**English** · [简体中文](README.zh-CN.md)

Planly solves planning problems in field service, logistics and transport, and staff scheduling.

This guide explains how agents connect to Planly. Identify your platform and client, follow the matching setup guide, and ask the user to sign in and authorize access if needed. To verify the connection, query the user’s available credits and report the balance.

## Inspect the current client

Identify the **agent platform** hosting this conversation and the **client** it is running in. Use the app or site name, CLI identity, or IDE extension name shown by the host. For example, the Codex extension in VS Code is **Codex / IDE extension**. If the platform is unclear, or you still need the client type to choose a route, ask only for that missing detail.

## Choose a setup guide

Match the platform and client to one row. If no dedicated row matches, use general Skill + MCP setup only when the client meets the requirements in the last row. Otherwise, tell the user which capability is missing.

| Agent platform | Client | Recommended setup | Guide (in Chinese) |
| --- | --- | --- | --- |
| ChatGPT | Web or desktop app | Install **Planly** from the ChatGPT Plugins directory and authorize its built-in connection. | [ChatGPT plugin](docs/integrations/chatgpt.md) |
| WorkBuddy | Desktop app | Open the **Planly Planning Assistant** Buddy app and use its built-in connector. | [Buddy app](docs/integrations/workbuddy.md) |
| Codex | Local CLI or IDE extension | Install the standalone Planly Skill and configure MCP with its bundled Codex script. | [Codex](docs/integrations/codex.md) |
| Other platform or client | Supports Skills, Streamable HTTP MCP, and compatible OAuth | Install the standalone Planly Skill and register its MCP endpoint in the client. | [General setup](docs/integrations/generic.md) |

Reuse components already installed for the selected route. For a plugin or app, confirm that the connection belongs to Planly. For standalone setup, follow the [installation guide](docs/integrations/generic.md#安装-skill) to install or update `planly-integrated-planning-assistant` to the latest on this repository’s `main` branch. Confirm that the client has loaded the Skill and uses the MCP URL in its bundled `config/system-endpoint.json`. Reuse an existing `gateway` connection to that URL. Name new connections `planly`. If the components are in place and the authorized connection exposes the credit balance tool in this conversation, go straight to [Verify the connection](#verify-the-connection).

Follow the selected guide for any missing steps. If several connections could belong to the intended account, confirm which one to use. When the user needs to click or authorize access, give the exact menu or button. If the required entry is unavailable, report which entry or permission is missing.

## Sign in

If authorization is required, ask the user to register or sign in on the Planly OAuth page opened by the client. Continue after authorization. If the user cancels, stop setup.

## Verify the connection

Find `gateway.credits.get_me` in the current Planly connection and call it with `{}` using the tool name shown by the client. When the call succeeds and returns a numeric `available_credits`, report the balance and finish setup. Zero is a valid balance. If the tool is missing, the call fails, or the balance is missing, tell the user where verification stopped.

[Maintainer notes](CONTRIBUTING.md)
