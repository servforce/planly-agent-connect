# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Keep the shared setup prompt on Planly’s MCP access page. State why the user wants to use Planly and ask the agent to follow the [setup guide’s direct Markdown link](https://raw.githubusercontent.com/servforce/planly-agent-connect/main/connect.md). Both READMEs introduce the repository and point to the same guide. When a platform integration becomes available to users, link its instructions from the setup guide.

Maintain the Planly Skill source in `skills/planly-integrated-planning-assistant/` in this repository. The [agent setup guide](connect.md) links to the complete Skill directory on this repository’s `main` branch for standalone installation and updates. Keep the directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`. When the connection check changes, update the guide and the Skill instructions.

## Verify Skill changes

Keep the version in `VERSION` aligned with the metadata in `SKILL.md`.

Run `python3 -m unittest discover -s tests` from the repository root to check the setup guide and Skill instructions.
