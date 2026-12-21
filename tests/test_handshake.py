import tempfile
import unittest
from pathlib import Path

from handshake import preview

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "cooling-bracket"


class PreviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "workspace"
        self.root.mkdir()
        self.agreement = self.root / "HANDSHAKE.md"
        self.log = self.root / "THREAD.md"
        self.agreement.write_text("Revision 1", encoding="utf-8")
        self.log.write_text("## T-17 | 2026-12-21 | Maya | open\nDrawing B\n", encoding="utf-8")

    def test_selects_one_task(self):
        result = preview(DEMO, "T-17")
        self.assertIn("CN-5 rev 2", result)
        self.assertIn("Decision owner: Alex", result)
        self.assertNotIn("PK-3", result)

    def test_new_entry_and_new_agreement_visible_on_reconnect(self):
        self.assertIn("Revision 1", preview(self.root, "T-17"))
        self.agreement.write_text("Revision 2, drawing C", encoding="utf-8")
        with self.log.open("a", encoding="utf-8") as log:
            log.write("\n## T-17 | 2026-12-21 | Sam | review\nRecheck required\n")
        result = preview(self.root, "T-17")
        self.assertIn("Revision 2, drawing C", result)
        self.assertNotIn("Revision 1", result)
        self.assertLess(result.index("Drawing B"), result.index("Recheck required"))

    def test_exact_task(self):
        with self.assertRaisesRegex(ValueError, "no records"):
            preview(self.root, "T-1")

    def test_missing_agreement(self):
        self.agreement.unlink()
        with self.assertRaises(FileNotFoundError):
            preview(self.root, "T-17")

    def test_malformed_record(self):
        self.log.write_text("## T-17 | 2026-12-21\nIncomplete", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "incomplete record"):
            preview(self.root, "T-17")

    def test_empty_log(self):
        self.log.write_text("", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "empty THREAD"):
            preview(self.root, "T-17")

    def test_external_link(self):
        outside = self.root.parent / "other.md"
        outside.write_text("Private", encoding="utf-8")
        self.agreement.unlink()
        try:
            self.agreement.symlink_to(outside)
        except OSError:
            self.skipTest("symlinks unsupported")
        with self.assertRaisesRegex(ValueError, "inside the workspace"):
            preview(self.root, "T-17")
