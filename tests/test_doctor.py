import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from boundarykit.doctor import run  # noqa: E402
from boundarykit.packet import scaffold  # noqa: E402


class DoctorTests(unittest.TestCase):
    def test_finds_valid_and_invalid_packets(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "packets").mkdir()
            (root / "packets" / "good.md").write_text(scaffold("demo"), encoding="utf-8")
            (root / "packets" / "bad.md").write_text("nothing here\n", encoding="utf-8")
            checks = run(str(root))
            packet_checks = [c for c in checks if c.name == "packet"]
            self.assertEqual(len(packet_checks), 2)
            self.assertEqual(sorted(c.level for c in packet_checks), ["fail", "ok"])

    def test_reports_no_packets_dir(self):
        with tempfile.TemporaryDirectory() as directory:
            checks = run(directory)
            self.assertTrue(
                any(c.name == "packets" and c.level == "info" for c in checks)
            )


if __name__ == "__main__":
    unittest.main()
