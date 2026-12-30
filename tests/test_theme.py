"""Check desktop artwork and stock-only theme switching."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "package/usr/bin/bilinux-theme"
ART = ROOT / "assets/studio"
NAMES = ("orbit", "prism", "synapse")


class ThemeTest(unittest.TestCase):
    def test_collection(self):
        gallery = (ART / "index.html").read_text()
        icons = {p.name for p in (ART / "orbit/icons").glob("*.svg")}
        self.assertEqual(len(icons), 16)
        for name in NAMES:
            folder = ART / name
            self.assertEqual(icons, {p.name for p in (folder / "icons").glob("*.svg")})
            for path in [folder / "logo.svg", *(folder / "icons").glob("*.svg")]:
                self.assertTrue(ET.parse(path).getroot().tag.endswith("}svg"))
            colors = json.loads((ROOT / f"package/usr/share/bilinux/themes/{name}.json").read_text())
            roles = "background surface inactive border muted text foreground focus secondary urgent"
            self.assertIn(" ".join(colors[k][1:] for k in roles.split()), gallery)

    @unittest.skipIf(os.geteuid() == 0, "desktop users only")
    def test_switch_and_protect(self):
        for session in ("i3", "sway"):
            with tempfile.TemporaryDirectory() as base:
                env = dict(os.environ, XDG_CONFIG_HOME=base)
                target = Path(base) / session / "config"
                target.parent.mkdir()
                shutil.copyfile(ROOT / "package/etc/skel/.config" / session / "config", target)
                stock = target.read_bytes()
                refresh = b"i3-msg restart" if session == "i3" else b"Super+Shift+C"
                for name in NAMES:
                    result = subprocess.run([CLI, "apply", name, session], env=env,
                                            check=True, capture_output=True)
                    self.assertIn(refresh, result.stdout)
                    self.assertIn(f"/{name}.jpg", target.read_text())
                result = subprocess.run([CLI, "restore", session], env=env,
                                        check=True, capture_output=True)
                self.assertIn(refresh, result.stdout)
                self.assertEqual(stock, target.read_bytes())
                target.write_bytes(stock + b"# private\n")
                result = subprocess.run([CLI, "apply", "orbit", session], env=env, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(stock + b"# private\n", target.read_bytes())
