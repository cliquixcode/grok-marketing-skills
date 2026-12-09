"""Structural tests for the skill library and the catalog."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_skills as vs  # noqa: E402


class SkillLibraryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills, cls.errors = vs.run()

    def test_no_validation_errors(self):
        self.assertEqual(self.errors, [])

    def test_every_language_has_the_same_number_of_skills(self):
        counts = {lang: sum(s.language == lang for s in self.skills) for lang in vs.LANGUAGES}
        self.assertEqual(len(set(counts.values())), 1, counts)

    def test_names_are_unique_per_language(self):
        for lang in vs.LANGUAGES:
            names = [s.meta["name"] for s in self.skills if s.language == lang]
            self.assertEqual(len(names), len(set(names)), lang)

    def test_every_skill_targets_grok_build(self):
        for skill in self.skills:
            self.assertIn("grok-build", skill.meta["compatible"], skill.id)

    def test_catalog_is_up_to_date(self):
        expected = vs.render_catalog(self.skills)
        self.assertEqual((ROOT / "catalog.json").read_text(encoding="utf-8"), expected)


class FrontmatterParserTest(unittest.TestCase):
    def test_parses_scalars_lists_and_nested_maps(self):
        meta, body = vs.parse_frontmatter(
            "---\nname: x\ntags: [a, b]\nhint: \"[brief]\"\nmetadata:\n  author: me\n---\n# Body\n"
        )
        self.assertEqual(meta["name"], "x")
        self.assertEqual(meta["tags"], ["a", "b"])
        self.assertEqual(meta["hint"], "[brief]")
        self.assertEqual(meta["metadata"], {"author": "me"})
        self.assertEqual(body, "# Body\n")

    def test_rejects_missing_frontmatter(self):
        with self.assertRaises(ValueError):
            vs.parse_frontmatter("# no frontmatter")


if __name__ == "__main__":
    unittest.main()
