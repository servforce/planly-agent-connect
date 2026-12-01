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
