# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Keep the shared setup prompt on Planly’s MCP access page. State why the user wants to use Planly and ask the agent to follow the linked English README. Both READMEs briefly introduce Planly and guide the agent through platform identification, authorization, and connection verification with a credit balance query. When adding a platform, update both routing tables and link the selected route to its [setup guide](docs/integrations/).

Maintain the Planly Skill source in `skills/planly-integrated-planning-assistant/` in this repository. The [general setup guide](docs/integrations/generic.md) links to the complete Skill directory on this repository’s `main` branch for standalone installation and updates. Keep the directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`. When the connection check changes, update the Skill instructions and both READMEs.

## Release the Skill package

Set the same version in `VERSION` and `SKILL.md`. To build and inspect the release files locally, run `python3 scripts/build_skill_release.py --output-dir dist`. The builder selects the public Skill files and writes `planly-skill-<version>.zip` with its SHA-256 checksum.

Pushing the matching `v<version>` tag runs the tests and publishes both files in a GitHub Release. Gateway pins the version and checksum in `gradle/planly-skill-release.json`. Plugin maintainers use the same release ZIP to populate the bundled Skill directory before building the plugin. Update the Gateway pin after the release assets are available.

For marketplace plugins and Buddy apps, document the user-facing entry point and its availability. The publisher keeps the original marketplace submission packages in its internal archive.

Run `python3 -m unittest discover -s tests` from the repository root. The tests check the setup guides and exercise the bundled Codex configuration script in temporary directories.
