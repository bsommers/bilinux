"""Local HMP protocol and output safety checks with a fake QEMU server."""
from pathlib import Path
import shlex
import socket
import subprocess
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/capture-screen"
PPM = b"P6\n2 1\n255\n\x01\x02\x03\x04\x05\x06"


class CaptureTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.monitor = self.root / "hmp"
        self.output = self.root / "private frames" / "screen.ppm"
        self.output.parent.mkdir()

    def exchange(self, frame=PPM, race=False, prompt=True):
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as server:
            server.settimeout(4)
            server.bind(str(self.monitor))
            server.listen()
            with subprocess.Popen(
                [SCRIPT, self.monitor.name, self.output.relative_to(self.root),
                 "--timeout", "3"],
                cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            ) as proc:
                conn, _ = server.accept()
                with conn:
                    conn.settimeout(3)
                    conn.sendall(b"QEMU monitor\r\n(qemu) ")
                    with conn.makefile("rb") as stream:
                        command, path = shlex.split(stream.readline().decode())
                    self.assertEqual(command, "screendump")
                    self.assertTrue(Path(path).is_absolute())
                    if frame is not None:
                        Path(path).write_bytes(frame)
                    if race:
                        self.output.write_bytes(b"prior")
                    self.assertFalse(self.output.exists() and not race)
                    if prompt:
                        conn.sendall(b"\r\n(qe")
                        conn.sendall(b"mu) ")
                out, err = proc.communicate(timeout=5)
                return proc.returncode, out, err

    def test_capture(self):
        status, stdout, stderr = self.exchange()
        self.assertEqual(status, 0, stderr)
        self.assertEqual(Path(stdout.decode().strip()), self.output)
        self.assertEqual(self.output.read_bytes(), PPM)
        self.assertEqual(self.output.stat().st_mode & 0o777, 0o600)

    def test_refuse_existing_output_before_connect(self):
        self.output.write_bytes(b"prior")
        proc = subprocess.run([SCRIPT, self.monitor, self.output], capture_output=True)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn(b"already exists", proc.stderr)
        self.assertEqual(self.output.read_bytes(), b"prior")

    def test_competing_writer_wins(self):
        self.assertNotEqual(self.exchange(race=True)[0], 0)
        self.assertEqual(self.output.read_bytes(), b"prior")

    def test_missing_second_prompt(self):
        self.assertNotEqual(self.exchange(prompt=False)[0], 0)
        self.assertFalse(self.output.exists())

    def test_incomplete_frame(self):
        self.assertNotEqual(self.exchange(frame=PPM[:-1])[0], 0)
        self.assertFalse(self.output.exists())

    def test_missing_frame(self):
        self.assertNotEqual(self.exchange(frame=None)[0], 0)
        self.assertFalse(self.output.exists())
