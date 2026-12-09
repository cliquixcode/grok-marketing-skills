"""End-to-end tests for install.sh in an isolated HOME (POSIX only)."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@unittest.skipUnless(shutil.which("bash"), "bash not available")
class InstallerTest(unittest.TestCase):
    def setUp(self):
        self.home = Path(tempfile.mkdtemp())
        # work on a copy so the installer never writes into the real checkout (e.g. bot/.env)
        self.repo = self.home / "repo"
        shutil.copytree(ROOT, self.repo, ignore=shutil.ignore_patterns(".git", "__pycache__", ".env"))
        self.env = {**os.environ, "HOME": str(self.home), "GMS_BIN": str(self.home / "bin")}
        self.skills = self.home / ".grok" / "skills"

    def tearDown(self):
        shutil.rmtree(self.home, ignore_errors=True)

    def run_installer(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            ["bash", str(self.repo / "install.sh"), *args], env=self.env, cwd=self.home,
            capture_output=True, text=True, check=True,
        )

    def installed(self) -> set[str]:
        return {p.name for p in self.skills.iterdir() if p.is_dir()}

    def test_grok_build_install_switch_language_and_uninstall(self):
        self.run_installer("--target", "grok-build", "--lang", "pt-BR")
        self.assertIn("anti-slop-carrossel", self.installed())
        self.assertTrue((self.skills / "anti-slop-carrossel" / "SKILL.md").is_file())

        self.run_installer("--target", "grok-build", "--lang", "en")
        self.assertIn("anti-slop-carousel", self.installed())
        self.assertNotIn("anti-slop-carrossel", self.installed())

        self.run_installer("--target", "grok-build", "--uninstall")
        self.assertEqual(self.installed(), set())

    def test_does_not_touch_foreign_skills(self):
        foreign = self.skills / "my-own-skill"
        foreign.mkdir(parents=True)
        self.run_installer("--target", "grok-build")
        self.run_installer("--target", "grok-build", "--uninstall")
        self.assertTrue(foreign.is_dir())

    def test_project_scope(self):
        self.run_installer("--target", "grok-build", "--scope", "project", "--lang", "en")
        self.assertTrue((self.home / ".grok" / "skills" / "ad-hook-stacking" / "SKILL.md").is_file())

    def test_grok_bot_launcher(self):
        self.run_installer("--target", "grok-bot", "--lang", "en")
        launcher = self.home / "bin" / "grok-marketing"
        self.assertTrue(os.access(launcher, os.X_OK))
        result = subprocess.run([str(launcher), "--list"], env=self.env, capture_output=True, text=True, check=True)
        self.assertIn("ad-hook-stacking", result.stdout)


if __name__ == "__main__":
    unittest.main()
