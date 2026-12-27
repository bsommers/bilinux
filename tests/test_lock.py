"""Exercise the offline lock CLI against the current Debian package database."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "package/usr/bin/bilinux-lock"


class LockTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sample = self.root / "train data.csv"
        self.sample.write_text("1,2\n")
        self.manifest = self.root / "lock.json"

    def cli(self, action, *args, expected=0):
        result = subprocess.run([CLI, action, self.manifest, *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr + result.stdout)
        return result.stdout

    def test_relocatable(self):
        self.cli("capture", "--input", self.sample.name)
        self.assertEqual(self.manifest.stat().st_mode & 0o777, 0o600)
        saved = json.loads(self.manifest.read_text())
        self.assertIn("rustc", saved["requested"])
        self.assertIn("xorg", saved["requested"])
        self.assertNotIn(str(self.root), self.manifest.read_text())
        moved = self.root / "new"
        moved.mkdir()
        self.sample = self.sample.rename(moved / self.sample.name)
        self.manifest = self.manifest.rename(moved / self.manifest.name)
        self.cli("verify")
        self.sample.write_text("1,3\n")
        self.assertIn(self.sample.name, self.cli("verify", expected=1))
        self.sample.unlink()
        self.cli("verify", expected=2)

    def test_core_and_drift(self):
        self.cli("capture", "--profile", "core")
        self.cli("capture", expected=2)
        saved = json.loads(self.manifest.read_text())
        self.assertNotIn("rustc", saved["requested"])
        self.cli("verify")
        for field in ("architecture", "kernel", "packages"):
            self.manifest.write_text(json.dumps({**saved, field: "changed"}))
            self.assertIn(field, self.cli("verify", expected=1))

    def test_invalid_inputs(self):
        self.cli("capture", "--input", "..", expected=2)
        link = self.root / "outside"
        link.symlink_to("/etc/os-release")
        self.cli("capture", "--input", link, expected=2)
        self.assertFalse(self.manifest.exists())
        self.manifest.write_text("[]")
        self.cli("verify", expected=2)
