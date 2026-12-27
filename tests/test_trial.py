"""A status marker alone must never qualify a Research installation."""
from pathlib import Path
import subprocess
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "qa/check-result"
GOOD = """BILINUX-BEGIN
Environment and inputs match the recorded manifest
PASS regression
PASS gcc
PASS g++
PASS gfortran
PASS rustc
PASS go
PASS R
PASS numpy
PASS scipy
PASS pandas
PASS matplotlib
PASS sklearn
PASS torch
PASS buildah
PASS podman
PASS kubectl
PASS nix
0 failed, 0 missing
PASS notebook plot and CPU predictions
{"architecture": "aarch64", "accuracy": 0.96, "macro_f1": 0.95}
BILINUX-PASSED
"""


class TrialTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.trial = root / "trial"
        self.trial.mkdir()
        (root / "architecture").write_text("arm64\n")
        (root / "source.sha256").write_text("a"*64 + "  out/bilinux-research-arm64.iso\n")
        self.install = self.trial / "install.log"
        self.install.write_text("bilinux-research-loaded\nDESKTOP-INSTALLED\n")

    def check(self, text):
        (self.trial / "result.log").write_text(text)
        return subprocess.run([CHECK, self.trial], capture_output=True).returncode

    def test_complete(self):
        self.assertEqual(self.check(GOOD), 0)

    def test_missing_install_evidence(self):
        self.install.write_text("DESKTOP-INSTALLED")
        self.assertNotEqual(self.check(GOOD), 0)

    def test_incomplete_suite(self):
        for change in ("", "FAIL torch", "PASS torch\nFAIL gcc"):
            self.assertNotEqual(self.check(GOOD.replace("PASS torch", change)), 0)
        self.assertNotEqual(self.check(GOOD.replace("0.96", "true")), 0)

    def test_conflicting_evidence(self):
        for text in [GOOD.rstrip() + "-suffix", "BILINUX-FAILED\n" + GOOD,
                     GOOD.replace("aarch64", "x86_64"), GOOD.replace("0.96", "0.42"),
                     GOOD.replace("0 failed", "1 failed"), GOOD + GOOD]:
            with self.subTest(text=text):
                self.assertNotEqual(self.check(text), 0)
