import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import skillctl


class SkillctlTest(unittest.TestCase):
    def setUp(self):
        self.skills = skillctl.load_catalog()

    def test_catalog_matches_skill_dirs(self):
        root = Path(__file__).resolve().parent.parent
        dirs = {p.name for p in (root / "skills").iterdir() if p.is_dir()}
        self.assertEqual({s["name"] for s in self.skills}, dirs)

    def test_search_finds_video_skills(self):
        self.assertEqual(skillctl.cmd_search(self.skills, Namespace(query="video")), 0)

    def test_install_copies_skill(self):
        with tempfile.TemporaryDirectory() as td:
            rc = skillctl.cmd_install(self.skills, Namespace(name="pc_build_config", to=td, force=False))
            self.assertEqual(rc, 0)
            self.assertTrue((Path(td) / "pc_build_config" / "SKILL.md").exists())
            rc = skillctl.cmd_install(self.skills, Namespace(name="pc_build_config", to=td, force=False))
            self.assertEqual(rc, 1)  # refuses to overwrite without --force


class UpdateTest(unittest.TestCase):
    def test_update_requires_existing_install(self):
        skills = skillctl.load_catalog()
        with tempfile.TemporaryDirectory() as tmp:
            args = Namespace(name="pc_build_config", to=tmp, force=False)
            self.assertEqual(skillctl.cmd_update(skills, args), 1)
            self.assertEqual(skillctl.cmd_install(skills, args), 0)
            marker = Path(tmp) / "pc_build_config" / "stale.txt"
            marker.write_text("old")
            self.assertEqual(skillctl.cmd_update(skills, args), 0)
            self.assertFalse(marker.exists())
            self.assertTrue((Path(tmp) / "pc_build_config" / "SKILL.md").exists())

if __name__ == "__main__":
    unittest.main()
