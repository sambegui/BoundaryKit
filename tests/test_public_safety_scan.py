import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest


SCANNER = pathlib.Path(__file__).resolve().parents[1] / "scripts/public-safety-scan"


class PublicSafetyScanTests(unittest.TestCase):
    def test_extensionless_text_is_scanned_and_binary_is_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "scripts").mkdir()
            scanner = root / "scripts/public-safety-scan"
            shutil.copyfile(SCANNER, scanner)
            # Synthetic marker, assembled so this test source is safe to publish.
            marker = "ghp_" + "x" * 24
            for filename in ("helper", "Makefile"):
                with self.subTest(filename=filename):
                    target = root / filename
                    target.write_text("# synthetic credential marker\n" + marker + "\n")
                    result = subprocess.run(
                        [sys.executable, str(scanner), filename], cwd=root,
                        capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                    self.assertIn(f"{filename}:2: github-token:", result.stdout)
            binary = root / "binary"
            binary.write_bytes(b"\x00" + marker.encode())
            result = subprocess.run(
                [sys.executable, str(scanner), "binary"], cwd=root,
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("0 text files scanned", result.stdout)


if __name__ == "__main__":
    unittest.main()
