"""Tests for core.log_manager module."""

import os
import shutil
import tempfile
import unittest

from core.log_manager import LogManager


class TestLogManager(unittest.TestCase):
    """Test encrypted log storage and retrieval."""

    def setUp(self):
        self._tmpdir = tempfile.mkdtemp()
        self._log_dir = os.path.join(self._tmpdir, "logs")
        self._key_file = os.path.join(self._tmpdir, "test.key")
        self._mgr = LogManager(self._log_dir, self._key_file)

    def tearDown(self):
        shutil.rmtree(self._tmpdir)

    def test_key_file_created(self):
        self.assertTrue(os.path.exists(self._key_file))

    def test_log_dir_created(self):
        self.assertTrue(os.path.isdir(self._log_dir))

    def test_append_and_read(self):
        self._mgr.append("h")
        self._mgr.append("i")
        entries = self._mgr.read_entries(self._mgr._today())
        self.assertEqual(len(entries), 2)
        self.assertEqual(entries[0]["char"], "h")
        self.assertEqual(entries[1]["char"], "i")

    def test_read_text(self):
        for ch in "hello":
            self._mgr.append(ch)
        text = self._mgr.read_text(self._mgr._today())
        self.assertEqual(text, "hello")

    def test_backspace_in_read_text(self):
        for ch in ["h", "e", "x", "BACKSPACE", "l"]:
            self._mgr.append(ch)
        text = self._mgr.read_text(self._mgr._today())
        self.assertEqual(text, "hel")

    def test_available_dates(self):
        self._mgr.append("a")
        dates = self._mgr.available_dates()
        self.assertIn(self._mgr._today(), dates)

    def test_delete_logs(self):
        self._mgr.append("a")
        today = self._mgr._today()
        self._mgr.delete_logs(today)
        self.assertEqual(self._mgr.read_entries(today), [])

    def test_read_nonexistent_date(self):
        self.assertEqual(self._mgr.read_entries("1999-01-01"), [])

    def test_encryption_key_reuse(self):
        self._mgr.append("x")
        mgr2 = LogManager(self._log_dir, self._key_file)
        entries = mgr2.read_entries(self._mgr._today())
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["char"], "x")

    def test_window_title_stored(self):
        self._mgr.append("a", window_title="Firefox")
        entries = self._mgr.read_entries(self._mgr._today())
        self.assertEqual(entries[0]["window"], "Firefox")


if __name__ == "__main__":
    unittest.main()
