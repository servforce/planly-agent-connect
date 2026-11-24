# Maintaining the Planly agent integration

Write setup instructions for readers arriving from GitHub. Call the service they connect to **Planly**.

Update the English and Chinese READMEs in the same commit when the shared setup prompt, platform entry points, verification criteria, or pinned Skill version changes. Keep client-specific steps in the corresponding [setup guide](docs/integrations/).

The standalone Skill is based on the [v1.3.13 source in the Planly Plugin repository](https://github.com/servforce/planly-plugin/tree/v1.3.13/plugins/planly/skills/planly-solver). When syncing upstream changes, keep this repository's Skill directory, frontmatter name, and default invocation aligned on `planly-integrated-planning-assistant`.

For marketplace plugins and Buddy apps, document the user-facing entry point and its availability. The publisher keeps the original marketplace submission packages in its internal archive.

Run `python3 -m unittest discover -s tests` from the repository root to test the bundled Codex configuration script in temporary directories.
