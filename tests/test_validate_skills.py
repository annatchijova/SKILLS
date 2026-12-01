import tempfile
import unittest
from pathlib import Path

from tools.validate_skills import validate_file


class ValidatorTests(unittest.TestCase):
    FIXTURES = Path(__file__).parent / "fixtures"

    def fixture(self, name):
        return validate_file(self.FIXTURES / name / "SKILL.md", self.FIXTURES)

    def test_on_disk_fixtures(self):
        errors, warnings = self.fixture("valid-skill")
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        self.assertTrue(any("duplicate key" in error for error in self.fixture("duplicate-key")[0]))
        self.assertTrue(self.fixture("invalid-yaml")[0])
        self.assertTrue(any(": name:" in error for error in self.fixture("invalid-name")[0]))
        self.assertTrue(any("local reference" in error for error in self.fixture("missing-reference")[0]))

    def check(self, content: str):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "demo-skill" / "SKILL.md"
            path.parent.mkdir()
            path.write_text(content, encoding="utf-8")
            return validate_file(path, path.parent.parent)

    def test_valid_fixture(self):
        errors, warnings = self.check("---\nname: demo-skill\ndescription: Use this skill when testing fixtures.\n---\n# Body\n")
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_duplicate_key_is_invalid(self):
        errors, _ = self.check("---\nname: demo-skill\nname: other\ndescription: valid\n---\n")
        self.assertTrue(any("duplicate key" in error for error in errors))

    def test_unquoted_colon_is_invalid_yaml(self):
        errors, _ = self.check("---\nname: demo-skill\ndescription: Use this when asking: why?\n---\n")
        self.assertTrue(any("valid YAML mapping" in error for error in errors))

    def test_name_and_description_limits(self):
        errors, _ = self.check("---\nname: Demo--skill\ndescription: " + "x" * 1025 + "\n---\n")
        self.assertTrue(any(": name:" in error for error in errors))
        self.assertTrue(any(": description:" in error for error in errors))

    def test_negative_local_reference(self):
        errors, _ = self.check("---\nname: demo-skill\ndescription: valid\n---\nSee references/missing.md\n")
        self.assertTrue(any("local reference" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
