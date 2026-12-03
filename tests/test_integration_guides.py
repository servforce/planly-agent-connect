import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "planly-integrated-planning-assistant"
GUIDE = ROOT / "connect.md"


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
        self.assertRegex(verification, r"查询[^。]*可用积分")
        self.assertIn("0", verification)

    def test_skill_specifies_how_to_query_the_balance(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("`planly.credits.get`", skill)
        self.assertIn("`{}`", skill)
        self.assertIn("`available_credits`", skill)

    def test_skill_routes_explicit_queries_to_cards_and_follow_up_to_data(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        query_section = skill.split("## 查询场景、积分和任务\n", 1)[1].split("\n## ", 1)[0]
        follow_up = (SKILL / "references/job-follow-up.md").read_text(encoding="utf-8")
        workflow = skill.split("## 准备和提交求解\n", 1)[1] + follow_up
        for label, query in (
            ("可用积分", "planly.credits.get"),
            ("近期任务", "planly.solver_jobs.list"),
            ("指定任务的状态", "planly.solver_jobs.get_status"),
        ):
            with self.subTest(query=query):
                self.assertIn(f"| {label} | `{query}_card` |", query_section)
                self.assertIn(f"`{query}`", query_section)
                self.assertIn(f"`{query}`", workflow)
                self.assertNotIn(f"`{query}_card`", workflow)

    def test_install_uses_the_complete_skill_directory_on_main(self):
        guide = GUIDE.read_text(encoding="utf-8")
        install_section = guide.split("## 安装 Skill\n", 1)[1].split("\n## ", 1)[0]
        links = re.findall(r"\]\((https://github\.com/servforce/planly-agent-connect/tree/[^)]+)\)", install_section)
        self.assertEqual(links, [f"https://github.com/servforce/planly-agent-connect/tree/main/skills/{SKILL.name}"])
        self.assertNotRegex(install_section, r"\b[vV]?\d+\.\d+\.\d+\b")
        self.assertTrue((SKILL / "SKILL.md").is_file())

    def test_skill_metadata_matches_directory_and_version(self):
        version = (SKILL / "VERSION").read_text(encoding="utf-8").strip()
        lines = (SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines()
        self.assertIn(f"name: {SKILL.name}", lines)
        self.assertIn(f'  version: "{version}"', lines)

    def test_skill_resolves_addresses_before_requesting_choices(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")

        self.assertLess(
            skill.index("planly.addresses.geocode_batch"),
            skill.index("planly.ui.prepare_choice_card"),
        )
        self.assertIn("即使返回多个候选，也直接采用唯一明确匹配的地址", skill)
        self.assertIn("将规范地址和坐标写回对应地点", skill)
        self.assertIn("只为仍有歧义的原地址建单选组", skill)
        self.assertIn("只请用户补充该地点的文本地址信息", skill)
        self.assertIn("唯一候选的门牌、城市与原地址冲突时", skill)
