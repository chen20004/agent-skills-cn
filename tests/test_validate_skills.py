import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import validate_skills


def make_repo(root, name="demo_skill", yaml_name=None, list_in_readme=True):
    d = root / "skills" / name
    d.mkdir(parents=True)
    (d / "SKILL.md").write_text("# Demo\n\nDo the thing.\n", encoding="utf-8")
    (d / "skill.yaml").write_text(
        f'name: "{yaml_name or name}"\ntitle: "Demo"\ndescription: "Demo skill used by the validator unit tests."\ncategory: "Test"\n',
        encoding="utf-8")
    link = f"[Demo](skills/{name}/SKILL.md)" if list_in_readme else "nothing"
    (root / "README.md").write_text(f"# Repo\n\n{link}\n", encoding="utf-8")


class ValidateSkillsTest(unittest.TestCase):
    def test_valid_repo_passes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); make_repo(root)
            self.assertEqual(validate_skills.validate(root), [])

    def test_name_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); make_repo(root, yaml_name="other")
            self.assertTrue(any("name is" in p for p in validate_skills.validate(root)))

    def test_unlisted_skill_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); make_repo(root, list_in_readme=False)
            self.assertTrue(any("not listed" in p for p in validate_skills.validate(root)))


    def test_catalog_mismatch_is_reported(self):
        import json
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); make_repo(root)
            (root / "catalog.json").write_text(json.dumps({"skills": [{
                "name": "demo_skill", "title": "Wrong",
                "description": "Demo skill used by the validator unit tests.",
                "category": "Test", "path": "skills/demo_skill"}]}), encoding="utf-8")
            self.assertTrue(any("catalog title" in p for p in validate_skills.validate(root)))


if __name__ == "__main__":
    unittest.main()
