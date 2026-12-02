# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Keep the shared setup prompt on Planly’s MCP access page. State why the user wants to use Planly and ask the agent to follow the [setup guide’s direct Markdown link](https://raw.githubusercontent.com/servforce/planly-agent-connect/main/connect.md). Both READMEs introduce the repository and point to the same guide. When a platform integration becomes available to users, link its instructions from the setup guide.

Maintain the Planly Skill source in `skills/planly-integrated-planning-assistant/` in this repository. The [agent setup guide](connect.md) links to the complete Skill directory on this repository’s `main` branch for standalone installation and updates. Keep the directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`. When the connection check changes, update the guide and the Skill instructions.

## Release the Skill package

Set the same version in `VERSION` and `SKILL.md`. To build and inspect the release files locally, run `python3 scripts/build_skill_release.py --output-dir dist`. The builder selects the public Skill files and writes `planly-skill-<version>.zip` with its SHA-256 checksum.

Pushing the matching `v<version>` tag runs the tests and publishes both files in a GitHub Release. Gateway pins the version and checksum in `gradle/planly-skill-release.json`. Update the Gateway pin after the release assets are available.

Run `python3 -m unittest discover -s tests` from the repository root. The tests check the setup guide and the release ZIP.
