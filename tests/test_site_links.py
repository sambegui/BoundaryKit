import pathlib
import subprocess
import sys
import tempfile
import unittest


CHECKER = pathlib.Path(__file__).resolve().parents[1] / "scripts/check-site-links.py"


class SiteLinkTests(unittest.TestCase):
    def test_resolves_local_pages_assets_and_fragments_without_fetching_external_urls(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "docs").mkdir()
            (root / "asset.svg").write_text("<svg/>")
            (root / "index.html").write_text(
                '<a href="docs/guide.html#section">Guide</a>'
                '<a href="https://external.invalid/page">External</a>'
                '<img src="/asset.svg">'
            )
            (root / "docs/guide.html").write_text(
                '<h1 id="section">Guide</h1><a href="../">Home</a>'
            )
            result = subprocess.run(
                [sys.executable, str(CHECKER), str(root)], capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_reports_missing_page_and_missing_fragment(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            (root / "index.html").write_text(
                '<a href="missing.html">Missing page</a>'
                '<a href="#missing">Missing fragment</a>'
            )
            result = subprocess.run(
                [sys.executable, str(CHECKER), str(root)], capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("missing.html", result.stdout)
            self.assertIn("#missing", result.stdout)


if __name__ == "__main__":
    unittest.main()
