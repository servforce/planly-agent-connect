# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Keep one short setup prompt for all platforms and one recommended route per platform and client combination. Update both READMEs together and put client-specific steps in the corresponding [setup guide](docs/integrations/).

The standalone Skill is based on the [v1.3.13 source in the Planly Plugin repository](https://github.com/servforce/planly-plugin/tree/v1.3.13/plugins/planly/skills/planly-solver). Keep its directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`. When the connection check changes, update the Skill instructions and both READMEs. Point the [general setup guide](docs/integrations/generic.md) at the commit containing the matching Skill version.

For marketplace plugins and Buddy apps, document the user-facing entry point and its availability. The publisher keeps the original marketplace submission packages in its internal archive.

Run `python3 -m unittest discover -s tests` from the repository root to test the bundled Codex configuration script in temporary directories.
