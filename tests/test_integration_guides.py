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

    def test_chatgpt_web_and_desktop_share_the_marketplace_route(self):
        guide = "docs/integrations/chatgpt.md"
        for filename, clients in (("README.md", ("web", "desktop")), ("README.zh-CN.md", ("网页端", "桌面端"))):
            with self.subTest(filename=filename):
                rows = [row for row in (ROOT / filename).read_text().splitlines() if row.startswith("| ChatGPT |")]
                self.assertEqual(len(rows), 1)
                for client in clients:
                    self.assertIn(client, rows[0].lower())
                self.assertEqual(route_links(rows[0]), [guide])
        self.assertIn("(https://chatgpt.com/plugins)", (ROOT / guide).read_text())

    def test_codex_login_uses_the_reported_connection_name(self):
        guide = (ROOT / "docs/integrations/codex.md").read_text(encoding="utf-8")
        self.assertIn("`server_name`", guide)
        self.assertIn("`codex mcp login planly --scopes gateway:mcp,offline_access`", guide)

    def test_general_install_uses_the_complete_skill_directory_on_main(self):
        guide = (ROOT / "docs/integrations/generic.md").read_text(encoding="utf-8")
        install_section = guide.split("## 安装 Skill\n", 1)[1].split("\n## ", 1)[0]
        links = re.findall(r"\]\((https://github\.com/servforce/planly-agent-connect/tree/[^)]+)\)", install_section)
        self.assertEqual(links, [f"https://github.com/servforce/planly-agent-connect/tree/main/skills/{SKILL.name}"])
        self.assertNotRegex(install_section, r"\b[vV]?\d+\.\d+\.\d+\b")
        self.assertTrue((SKILL / "SKILL.md").is_file())
