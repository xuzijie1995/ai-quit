"""Exercise the public installation paths without accessing real user profiles."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "ai-quit"
PAYLOAD = ("SKILL.md", "agents/openai.yaml")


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

    def check_archive(self, path):
        with zipfile.ZipFile(path) as archive:
            self.assertEqual(sorted(archive.namelist()), sorted("ai-quit/" + f for f in PAYLOAD))
            for f in PAYLOAD:
                self.assertEqual(archive.read("ai-quit/" + f), (SKILL / f).read_bytes())

    def test_download_and_fresh_pack_match_source(self):
        self.check_archive(ROOT / "dist" / "ai-quit.zip")
        self.installer("--pack")
        self.assertFalse(self.target.exists())
        self.check_archive(self.home / "ai-quit.zip")

    def test_install_keeps_explicit_trigger_and_local_changes(self):
        self.installer()
        for f in PAYLOAD:
            self.assertEqual((self.target / f).read_bytes(), (SKILL / f).read_bytes())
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
