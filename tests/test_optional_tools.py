"""Exercise local integrity and collision handling without network access."""
import io
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "package/usr/bin/bilinux-tools"


@unittest.skipIf(os.geteuid() == 0, "per-user installer refuses root")
class ToolTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.env = dict(HOME=tmp.name, PATH=f"{tmp.name}:/usr/bin:/bin")
        # The test copy pins a tiny, local fixture. Never run the fixture executable.
        self.archive = self.home / "fixture"
        with tarfile.open(self.archive, "w:gz") as archive:
            for name in ("release/goose", "release/bin/julia"):
                item = tarfile.TarInfo(name)
                item.mode = 0o755
                item.size = 4
                archive.addfile(item, io.BytesIO(b"test"))
        digest = hashlib.sha256(self.archive.read_bytes()).hexdigest()
        self.cli = self.home / "installer"
        self.cli.write_text(re.sub("hash=[0-9a-f]{64}", f"hash={digest}", SOURCE.read_text()))
        curl = self.home / "curl"
        curl.write_text('#!/bin/bash\ncp "$HOME/fixture" "${!#}"\n')
        curl.chmod(0o700)

    def command(self, action, tool, success=True):
        result = subprocess.run(["bash", self.cli, action, tool], env=self.env,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_install_and_offline_verification(self):
        for tool in ("goose", "julia"):
            self.command("install", tool)
            self.command("install", tool)
            self.command("verify", tool)
            link = self.home / ".local/bin" / tool
            self.assertTrue(link.is_symlink())
            link.write_text("changed")
            self.command("verify", tool, False)

    def test_preserve_existing_command(self):
        link = self.home / ".local/bin/goose"
        link.parent.mkdir(parents=True)
        link.write_text("local")
        self.command("install", "goose", False)
        self.assertEqual(link.read_text(), "local")

    def test_corrupt_download(self):
        self.archive.write_bytes(b"not an archive")
        self.command("install", "julia", False)
        self.assertFalse((self.home / ".local/bin/julia").is_symlink())
        self.assertEqual(list((self.home / ".local/share/bilinux/tools").iterdir()), [])
