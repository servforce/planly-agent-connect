import io
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from scripts.build_skill_release import PUBLIC_FILES, SKILL_DIR, SKILL_NAME, build_archive


class SkillReleaseTest(unittest.TestCase):
    def test_release_is_reproducible_and_matches_the_public_source_files(self):
        version, content = build_archive(SKILL_DIR)
        self.assertEqual((version, content), build_archive(SKILL_DIR))
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            expected = {f"{SKILL_NAME}/{name}" for name in PUBLIC_FILES}
            self.assertEqual(sorted(expected), archive.namelist())
            for name in PUBLIC_FILES:
                self.assertEqual((SKILL_DIR / name).read_bytes(), archive.read(f"{SKILL_NAME}/{name}"))

    def test_extra_files_are_excluded_and_version_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / SKILL_NAME
            shutil.copytree(SKILL_DIR, skill)
            (skill / ".env").write_text("unlisted-fixture", encoding="utf-8")
            self.assertEqual(build_archive(SKILL_DIR), build_archive(skill))
            (skill / "VERSION").write_text("2.0.0\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must match"):
                build_archive(skill)

    def test_release_instructs_the_agent_to_resolve_addresses_before_requesting_choices(self):
        _, content = build_archive(SKILL_DIR)
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            workflow = archive.read(f"{SKILL_NAME}/SKILL.md").decode("utf-8")

        self.assertLess(
            workflow.index("planly.addresses.geocode_batch"),
            workflow.index("planly.ui.prepare_choice_card"),
        )
        self.assertIn("即使返回多个候选，也直接采用唯一明确匹配的地址", workflow)
        self.assertIn("将规范地址和坐标写回对应地点", workflow)
        self.assertIn("只为仍有歧义的原地址建单选组", workflow)
        self.assertIn("只请用户补充该地点的文本地址信息", workflow)
        self.assertIn("唯一候选的门牌、城市与原地址冲突时", workflow)
