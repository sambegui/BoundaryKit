import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from boundarykit.cli import main  # noqa: E402


def run_cli(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(list(argv))
    return code, out.getvalue()


class CliTests(unittest.TestCase):
    def test_check_json_ok_on_worked_example(self):
        code, out = run_cli(
            "check", "--json", str(ROOT / "docs" / "worked-example.md")
        )
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertTrue(data["ok"])
        self.assertEqual(data["problems"], [])
        self.assertEqual(data["crossings"], 6)
        self.assertEqual(data["probes"], 12)
        self.assertEqual(data["evidence_level"], "example_only_design")

    def test_check_json_reports_problems_with_exit_1(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "packet.md"
            path.write_text("nothing here\n", encoding="utf-8")
            code, out = run_cli("check", "--json", str(path))
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertFalse(data["ok"])
        self.assertTrue(data["problems"])

    def test_check_accepts_multiple_paths(self):
        worked = str(ROOT / "docs" / "worked-example.md")
        code, out = run_cli("check", worked, worked)
        self.assertEqual(code, 0)
        self.assertEqual(out.count("OK    "), 2)

    def test_check_unreadable_path_returns_2(self):
        code, _out = run_cli("check", "/nonexistent/packet.md")
        self.assertEqual(code, 2)

    def test_new_interactive_fills_identity_fields(self):
        answers = ["my-owner", "L2", "3", "2026-01-01", "example_only_design"]
        with mock.patch("builtins.input", side_effect=answers):
            code, out = run_cli("new", "demo", "--interactive")
        self.assertEqual(code, 0)
        self.assertIn("owner/reviewer role `my-owner`", out)
        self.assertIn("risk tier `L2`", out)
        self.assertIn("revision `3`", out)
        self.assertIn("date `2026-01-01`", out)

    def test_init_creates_packets_precommit_and_packet(self):
        with tempfile.TemporaryDirectory() as directory:
            code, out = run_cli("init", directory, "--packet", "demo")
            self.assertEqual(code, 0, out)
            root = pathlib.Path(directory)
            self.assertTrue((root / "packets" / "demo.md").exists())
            pre = root / ".pre-commit-config.yaml"
            self.assertTrue(pre.exists())
            self.assertIn("boundarykit-check", pre.read_text())

    def test_schema_lists_sections_and_fields(self):
        code, out = run_cli("schema")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(
            [section["id_prefix"] for section in data["sections"]],
            ["BR", "CC", "PD", "DS", "RR"],
        )
        self.assertIn("evidence level", data["identity_fields"])
        self.assertTrue(data["probe_must_reference_crossing"])

    def test_check_text_output_unchanged(self):
        code, out = run_cli("check", str(ROOT / "docs" / "worked-example.md"))
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("OK    "))
        self.assertIn("crossings: 6  probes: 12", out)


if __name__ == "__main__":
    unittest.main()
