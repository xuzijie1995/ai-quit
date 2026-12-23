"""Exercise the public installation paths without accessing real user profiles."""
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("ai-quit", "ai-praise", "ai-roast")
PAYLOAD = ("SKILL.md", "agents/openai.yaml", "scripts/report.py", "assets/report.html", "assets/pages.html")


class Distribution(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.home = Path(sandbox.name)
        self.target = self.home / ".agents" / "skills" / "ai-quit"

    def installer(self, *args, succeeds=True):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        p = subprocess.run(
            [sys.executable, str(ROOT / "install.py"), *args],
            env=env, cwd=self.home, capture_output=True, text=True
        )
        self.assertEqual(p.returncode == 0, succeeds, p.stderr)

    def check_archive(self, path, skill="ai-quit"):
        with zipfile.ZipFile(path) as archive:
            self.assertEqual(sorted(archive.namelist()), sorted(skill + "/" + f for f in PAYLOAD))
            for f in PAYLOAD:
                self.assertEqual(archive.read(skill + "/" + f), (ROOT / skill / f).read_bytes())

    def test_download_and_fresh_pack_match_source(self):
        self.check_archive(ROOT / "dist" / "ai-quit.zip")
        self.installer("--pack")
        self.assertFalse(self.target.exists())
        self.check_archive(self.home / "ai-quit.zip")

    def test_install_keeps_explicit_trigger_and_local_changes(self):
        self.installer()
        for f in PAYLOAD:
            self.assertEqual((self.target / f).read_bytes(), (ROOT / "ai-quit" / f).read_bytes())
        config = (self.target / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("allow_implicit_invocation: false", config)
        note = self.target / "SKILL.md"
        note.write_bytes(b"personal copy")
        self.installer(succeeds=False)
        self.assertEqual(note.read_bytes(), b"personal copy")

    def test_pack_preserves_existing_file(self):
        path = self.home / "ai-quit.zip"
        path.write_bytes(b"previous build")
        self.installer("--pack", succeeds=False)
        self.assertEqual(path.read_bytes(), b"previous build")

    def test_all_installs_and_individual_packages(self):
        self.installer("--all")
        self.installer("--all", "--pack")
        for name in SKILLS:
            with self.subTest(name=name):
                target = self.target.parent / name
                for f in PAYLOAD:
                    self.assertEqual((ROOT / name / f).read_bytes(), (target / f).read_bytes())
                config = (target / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn("allow_implicit_invocation: false", config)
                self.assertIn("$" + name, config)
                for folder in (ROOT / "dist", self.home):
                    self.check_archive(folder / (name + ".zip"), name)

    def test_companions_can_be_added_without_changing_main(self):
        self.installer()
        self.assertEqual(list(self.target.parent.iterdir()), [self.target])
        marker = self.target / "SKILL.md"
        marker.write_bytes(b"personal")
        self.installer("--only", "ai-praise", "ai-roast")
        self.assertEqual(marker.read_bytes(), b"personal")
        for name in SKILLS[1:]:
            self.assertTrue((self.target.parent / name / "SKILL.md").is_file())

    def test_conflict_detected_before_writing_first_package(self):
        marker = self.home / "ai-roast.zip"
        marker.write_bytes(b"mine")
        self.installer("--pack", "--all", succeeds=False)
        self.assertEqual(marker.read_bytes(), b"mine")
        self.assertFalse((self.home / "ai-quit.zip").exists())

    def test_documentation_links(self):
        docs = ("README.md", "README.ja.md", "README.zh-CN.md")
        for name in docs:
            with self.subTest(name=name):
                doc = (ROOT / name).read_text(encoding="utf-8")
                links = re.findall(r"\]\(([^)]+)\)", doc)
                self.assertTrue(set(docs) - {name} <= set(links))
                for link in links:
                    if "://" not in link:
                        self.assertTrue((ROOT / link).is_file(), link)
                packages = [link.split("/main/")[-1] for link in links if link.endswith(".zip")]
                self.assertCountEqual(packages, [f"dist/{s}.zip" for s in SKILLS])
