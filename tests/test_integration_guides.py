import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "planly-integrated-planning-assistant"


def route_links(readme):
    rows = (line for line in readme.splitlines() if line.startswith("|"))
    return [link for row in rows for link in re.findall(r"\]\((docs/integrations/[^)]+)\)", row)]


class IntegrationGuideTests(unittest.TestCase):
    def test_both_languages_route_to_the_same_guides_and_balance_check(self):
        english = (ROOT / "README.md").read_text(encoding="utf-8")
        chinese = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
        routes = route_links(english)
        self.assertTrue(routes)
        self.assertEqual(routes, route_links(chinese))
        for readme in (english, chinese):
            self.assertIn("`gateway.credits.get_me`", readme)
            self.assertIn("`available_credits`", readme)
        self.assertIn("## 验证连接\n", chinese)
        for route in routes:
            with self.subTest(route=route):
                filename, _, anchor = route.partition("#")
                guide = (ROOT / filename).read_text(encoding="utf-8")
                section = guide
                if anchor:
                    heading = "## " + anchor + "\n"
                    self.assertIn(heading, guide)
                    section = guide.partition(heading)[2].split("\n## ", 1)[0]
                self.assertIn("(../../README.zh-CN.md#验证连接)", section)

    def test_general_install_pins_the_complete_versioned_skill_directory(self):
        version = (SKILL / "VERSION").read_text(encoding="utf-8").strip()
        guide = (ROOT / "docs/integrations/generic.md").read_text(encoding="utf-8")
        pattern = (
            rf"\[[^\]]*{re.escape(version)}[^\]]*\]\("
            rf"https://github\.com/servforce/planly-agent-connect/tree/[0-9a-f]{{40}}/skills/{SKILL.name}\)"
        )
        self.assertRegex(guide, pattern)
