# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Keep the shared setup prompt on Planly’s MCP access page. State why the user wants to use Planly and ask the agent to follow the linked English README. Both READMEs briefly introduce Planly and guide the agent through platform identification, authorization, and connection verification with a credit balance query. When adding a platform, update both routing tables and link the selected route to its [setup guide](docs/integrations/).

The standalone Skill was adapted from the [Planly Plugin repository](https://github.com/servforce/planly-plugin). The [general setup guide](docs/integrations/generic.md) links to the complete Skill directory on this repository’s `main` branch so installations and updates follow the latest contents. Keep the directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`. When the connection check changes, update the Skill instructions and both READMEs.

For marketplace plugins and Buddy apps, document the user-facing entry point and its availability. The publisher keeps the original marketplace submission packages in its internal archive.

Run `python3 -m unittest discover -s tests` from the repository root. The tests check the setup guides and exercise the bundled Codex configuration script in temporary directories.
