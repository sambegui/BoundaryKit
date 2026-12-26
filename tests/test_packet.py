import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from boundarykit.packet import check, scaffold  # noqa: E402


class PacketCheckTests(unittest.TestCase):
    def test_worked_example_passes(self):
        text = (ROOT / "docs" / "worked-example.md").read_text(encoding="utf-8")
        problems, summary = check(text)
        self.assertEqual(problems, [])
        self.assertEqual(len(summary.crossings), 6)
        self.assertEqual(len(summary.probes), 12)
        self.assertEqual(summary.evidence_level, "example_only_design")

    def test_scaffold_passes(self):
        problems, summary = check(scaffold("demo-work"))
        self.assertEqual(problems, [])
        self.assertEqual(summary.sections["Boundary record"], "BR-demo-work-1")
        self.assertEqual(summary.crossings, ["C1"])
        self.assertEqual(summary.probes, ["P01"])

    def test_missing_section_is_reported(self):
        text = scaffold("demo-work")
        text = text.replace("## 5. Recovery rehearsal record", "## appendix")
        problems, _ = check(text)
        self.assertIn("missing section: Recovery rehearsal record", problems)

    def test_mismatched_record_suffix_is_reported(self):
        text = scaffold("demo-work").replace("PD-demo-work-1", "PD-other-work-1")
        problems, _ = check(text)
        self.assertTrue(any("share a workload/revision suffix" in p for p in problems))

    def test_probe_referencing_unknown_crossing_is_reported(self):
        text = scaffold("demo-work").replace("| P01 | C1 |", "| P01 | C9 |")
        problems, _ = check(text)
        self.assertTrue(any("unknown crossing C9" in p for p in problems))
        self.assertIn("crossing C1 has no probe", problems)

    def test_design_level_packet_must_mark_not_run(self):
        text = scaffold("demo-work").replace("**NOT RUN**", "PASS")
        problems, _ = check(text)
        self.assertIn(
            "design-level evidence level must mark unexecuted checks NOT RUN", problems
        )


if __name__ == "__main__":
    unittest.main()
