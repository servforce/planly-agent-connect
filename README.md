# Connect your agent to Planly

**English** · [简体中文](README.zh-CN.md)

Use Planly Planning Assistant in your agent to find out which solvers your account can use. Clients that support Skills and remote MCP can install the standalone Skill and connect to Planly Gateway. If your platform offers a Planly plugin or app, you can enable it from the platform's marketplace.

## Copy this prompt into your agent

For local use, open this repository in your agent's workspace. Once the repository is public on GitHub, you can also share the same prompt with someone who has no local copy.

```text
Please connect Planly Planning Assistant to the agent I'm using. If planly-agent-connect is already in this workspace, read its README.md. The same instructions are available from the project entry point on GitHub.
https://github.com/servforce/planly-agent-connect/blob/main/README.md
Choose the setup for my client and reuse any existing Planly configuration. If I need to click a button or sign in to authorize access, show me where. Then use the Planly connection to check which solvers my account can use and tell me the result. Limit this request to setup and that read-only check.
```

## Choose a setup guide

Check which client is running and which Planly Skills, plugins, or connections it already has. If you find a connection, verify that it belongs to Planly and run the read-only check before adding anything missing. For a first-time setup, use the client's native integration when available. Otherwise, use the general guide if the client meets its requirements. Ask the user to clarify only if you cannot identify the client or tell which service owns the connection.

| Client | When to use this route | Guide (in Chinese) |
| --- | --- | --- |
| Any compatible agent | The client can load a complete Skill, register a remote HTTP MCP server, and use an OAuth client registered for it. | [Standalone Skill and remote MCP](docs/integrations/generic.md) |
| Codex CLI or IDE | The standalone Skill includes a configuration script. If the Planly Plugin is already installed, use its bundled connection. | [Codex](docs/integrations/codex.md) |
| ChatGPT desktop | Use the Planly plugin if your desktop client supports plugins and your workspace makes it available. | [Desktop plugin](docs/integrations/chatgpt.md#桌面插件) |
| ChatGPT web | Select your workspace's existing Planly connection. A user with permission to configure the workspace can also add a remote MCP server. | [Web connection](docs/integrations/chatgpt.md#网页端连接) |
| WorkBuddy | Use the published **Planly Planning Assistant** connector. The Buddy app is a separate entry point once it is released to your account. | [WorkBuddy](docs/integrations/workbuddy.md) |

## Verify the connection

Find `gateway.image_versions.list_available` in the tool catalog for the current Planly connection. The host may add a prefix to the name. Call the tool and report its result.

- If the call returns solver versions, confirm the connection and list the versions the account can use.
- If the call succeeds with an empty list, report “Connected. Your account currently has no available solvers.”
- If the tool has not loaded, authorization was canceled, or the call fails, tell the user which step stopped and what to do next in their client. Confirm success only after the tool returns a valid result.

This query checks account access. Creating a solve job requires separate confirmation from the user.

## Skill distribution

This repository includes the complete [planly-solver Skill](skills/planly-solver/), based on Planly's published [v1.3.13](https://github.com/servforce/planly-plugin/tree/v1.3.13/plugins/planly/skills/planly-solver). The platform guides explain where to enable marketplace plugins and the Buddy app. The publisher keeps the original marketplace submission packages in its internal archive.

From the repository root, maintainers can run `python3 -m unittest discover -s tests` to test the bundled Codex configuration script in temporary directories.

When the setup prompt, platform entry points, verification criteria, or Skill version change, update both READMEs in the same commit.
