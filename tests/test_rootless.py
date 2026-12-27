"""Exercise the rootless gate without requiring a container runtime in CI."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "qa/rootless"


class RootlessTest(unittest.TestCase):
    @unittest.skipIf(os.geteuid() == 0, "probe requires an ordinary user")
    def test_result_and_cleanup(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, body in {
                "gcc": 'cat >/dev/null; touch "$5"',
                "buildah": 'grep -q "^FROM scratch$" "$6/Containerfile"',
                "podman": """
test "$1" = --remote=false || exit 2
case "$2" in
    info) echo true ;;
    image) echo "$6" ;;
    run) echo "$PROBE_OUTPUT" ;;
    rmi) echo "$3" >removed; exit "$REMOVE_STATUS" ;;
    *) exit 2 ;;
esac
""",
            }.items():
                script = root / name
                script.write_text("#!/bin/sh\nset -eu\n" + body)
                script.chmod(0o700)
            good = "bilinux uid=1000 gid=1000"
            for output, removal, success in [(good, "0", True), ("wrong", "0", False),
                                             (good, "1", False)]:
                with self.subTest(output=output, removal=removal):
                    env = dict(os.environ, PATH=directory + ":" + os.environ["PATH"],
                               TMPDIR=directory, PROBE_OUTPUT=output, REMOVE_STATUS=removal)
                    result = subprocess.run([CHECK], cwd=root, env=env,
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode == 0, success, result.stderr)
                    self.assertEqual("PASS rootless" in result.stdout, success)
                    marker = root / "removed"
                    self.assertTrue(marker.read_text().startswith("localhost/bilinux-probe:"))
                    marker.unlink()
                    self.assertFalse(list(root.glob("tmp.*")))
