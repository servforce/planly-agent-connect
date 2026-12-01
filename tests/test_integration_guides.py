import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "planly-integrated-planning-assistant"
GUIDE = ROOT / "CONNECT.md"


class IntegrationGuideTests(unittest.TestCase):
    def test_both_readmes_link_to_the_guide_and_include_a_copyable_prompt(self):
        public_url = f"https://raw.githubusercontent.com/servforce/planly-agent-connect/main/{GUIDE.name}"
        for filename in ("README.md", "README.zh-CN.md"):
            with self.subTest(filename=filename):
                readme = (ROOT / filename).read_text(encoding="utf-8")
                self.assertIn(f"]({GUIDE.name})", readme)
                self.assertRegex(readme, rf"(?m)^```text\n.+\n{re.escape(public_url)}\n```$")

    def test_guide_verifies_the_connection_by_querying_available_credits(self):
        guide = GUIDE.read_text(encoding="utf-8")
        self.assertIn("](#验证连接)", guide)
        verification = guide.partition("## 验证连接\n")[2]
        self.assertRegex(verification, r"主动查询[^。]*可用积分")
        self.assertIn("0", verification)

    def test_skill_specifies_how_to_query_the_balance(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("`planly.credits.get`", skill)
        self.assertIn("`{}`", skill)
        self.assertIn("`available_credits`", skill)

    def test_install_uses_the_complete_skill_directory_on_main(self):
        guide = GUIDE.read_text(encoding="utf-8")
        install_section = guide.split("## 安装 Skill\n", 1)[1].split("\n## ", 1)[0]
        links = re.findall(r"\]\((https://github\.com/servforce/planly-agent-connect/tree/[^)]+)\)", install_section)
        self.assertEqual(links, [f"https://github.com/servforce/planly-agent-connect/tree/main/skills/{SKILL.name}"])
        self.assertNotRegex(install_section, r"\b[vV]?\d+\.\d+\.\d+\b")
        self.assertTrue((SKILL / "SKILL.md").is_file())
