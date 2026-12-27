import json
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import skillctl
from skill_data import category_aliases, read_json
from skill_search import plan, rank

ROOT = Path(__file__).resolve().parent.parent


class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = skillctl.load_catalog()
        cls.index = read_json(ROOT / "search-index.json")

    def search(self, query):
        return rank(self.index, self.skills, query,
                    aliases=category_aliases(self.skills), require_all=True)

    def test_chinese_search_finds_finance_skills(self):
        names = [s["name"] for s in self.search("理财")]
        self.assertIn("personal_finance_planning", names)
        self.assertIn("monthly_money_review", names)

    def test_multi_term_search_requires_every_group(self):
        names = [s["name"] for s in self.search("基金 存钱")]
        self.assertEqual(set(names),
                         {"monthly_money_review", "personal_finance_planning"})
        self.assertEqual(self.search("视频 zzzqqq"), [])

    def test_recommend_orders_prerequisites_first(self):
        ranked = rank(self.index, self.skills, "我想做抖音短视频涨粉")
        result = plan(self.skills, ranked[:5])
        order = [s["name"] for s in result["steps"]]
        self.assertLess(order.index("personal_brand"),
                        order.index("video_packaging_growth"))
        self.assertEqual(result["total_minutes"],
                         sum(s["minutes"] for s in result["steps"]))


class PackageTest(unittest.TestCase):
    def setUp(self):
        self.skills = skillctl.load_catalog()

    def test_profile_install_status_and_uninstall_guard(self):
        with tempfile.TemporaryDirectory() as td:
            args = Namespace(action="install", name="finance", to=td, force=False)
            self.assertEqual(skillctl.cmd_profile(self.skills, args), 0)
            lock = json.loads((Path(td) / "skills.lock.json").read_text("utf-8"))
            self.assertEqual(len(lock["skills"]), 5)
            status = Namespace(cmd="status", name=None, to=td, json=True)
            self.assertEqual(skillctl.cmd_manage(self.skills, status), 0)
            target = Path(td) / "monthly_money_review" / "SKILL.md"
            target.write_text(target.read_text("utf-8") + "\nlocal edit\n", "utf-8")
            remove = Namespace(cmd="uninstall", name="monthly_money_review",
                               to=td, force=False)
            with self.assertRaises(ValueError):
                skillctl.cmd_manage(self.skills, remove)
            self.assertTrue(target.exists())

    def test_export_all_formats(self):
        with tempfile.TemporaryDirectory() as td:
            args = Namespace(names=["video_prompt"], format="all", to=td)
            self.assertEqual(skillctl.cmd_export(self.skills, args), 0)
            self.assertTrue((Path(td) / "AGENTS.md").exists())
            self.assertTrue((Path(td) / ".claude/skills/video_prompt/SKILL.md").exists())
            self.assertTrue((Path(td) / ".cursor/rules/video_prompt.mdc").exists())
            self.assertTrue((Path(td) / "EXPORT.md").exists())


if __name__ == "__main__":
    unittest.main()
