import importlib.util
import pathlib
import tempfile
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_docs", ROOT / "site/build_docs.py")
BUILD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILD)


class DocsBuildTests(unittest.TestCase):
    def test_converts_document_links_without_rewriting_code_or_link_labels(self):
        with tempfile.TemporaryDirectory() as directory:
            source = pathlib.Path(directory) / "source.md"
            dest = pathlib.Path(directory) / "out/source.html"
            source.write_text(
                "# Guide\n\nRead [evidence-model.md](evidence-model.md#claims).\n\n"
                "Source path: `evidence-model.md`.\n\n"
                "```text\nevidence-model.md\n```\n"
            )
            BUILD.compile_file(str(source), str(dest), "../", None, None)
            html = dest.read_text()
            self.assertIn('href="evidence-model.html#claims">evidence-model.md</a>', html)
            self.assertIn("<code>evidence-model.md</code>", html)
            self.assertIn('class="language-text">evidence-model.md\n', html)

    def test_repository_diagram_is_served_as_a_local_site_asset(self):
        with tempfile.TemporaryDirectory() as directory:
            source = pathlib.Path(directory) / "source.md"
            dest = pathlib.Path(directory) / "out/source.html"
            source.write_text("# Diagram\n\n![Boundary hierarchy](../../site/assets/trust-boundary.svg)\n")
            BUILD.compile_file(str(source), str(dest), "../../", None, None)
            html = dest.read_text()
            self.assertIn('src="../../assets/trust-boundary.svg"', html)
            self.assertIn('alt="Boundary hierarchy"', html)


if __name__ == "__main__":
    unittest.main()
