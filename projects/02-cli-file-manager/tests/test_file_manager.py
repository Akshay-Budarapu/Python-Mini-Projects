"""Automated tests for WorkspaceFileManager."""

from pathlib import Path
import tempfile
import unittest

from src.file_manager import WorkspaceFileManager


class TestWorkspaceFileManager(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "ws"
        self.log = Path(self.tmp.name) / "ops.jsonl"
        self.fm = WorkspaceFileManager(self.root, log_path=self.log)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_create_no_silent_overwrite_and_preview(self) -> None:
        self.fm.create_file("a.txt", "hello world")
        with self.assertRaises(FileExistsError):
            self.fm.create_file("a.txt", "other")
        self.assertEqual(self.fm.preview_text("a.txt"), "hello world")

    def test_path_traversal_blocked(self) -> None:
        with self.assertRaises(PermissionError):
            self.fm.create_file("../escape.txt", "bad")

    def test_duplicate_detection_and_analytics(self) -> None:
        self.fm.create_file("d1.txt", "same content")
        self.fm.create_file("sub/d2.txt", "same content")
        self.fm.create_file("code.py", "x = 1")
        dups = self.fm.find_duplicates()
        self.assertEqual(len(dups), 1)
        analytics = self.fm.storage_analytics()
        self.assertEqual(analytics["total_files"], 3)
        self.assertEqual(analytics["duplicate_groups"], 1)

    def test_batch_rename_dry_run_vs_execute(self) -> None:
        self.fm.create_file("note.txt", "abc")
        plan = self.fm.batch_add_prefix(".txt", "old_", dry_run=True)
        self.assertEqual(len(plan), 1)
        self.assertTrue((self.root / "note.txt").exists())

        self.fm.batch_add_prefix(".txt", "old_", dry_run=False)
        self.assertTrue((self.root / "old_note.txt").exists())

    def test_backup_and_restore(self) -> None:
        self.fm.create_file("keep.txt", "important data")
        bkp = self.fm.backup_workspace(Path(self.tmp.name) / "backup.zip")
        count = self.fm.restore_backup(bkp, "restored")
        self.assertEqual(count, 1)
        self.assertEqual(self.fm.preview_text("restored/keep.txt"), "important data")
        self.assertGreaterEqual(len(self.fm.read_logs()), 2)


if __name__ == "__main__":
    unittest.main()
