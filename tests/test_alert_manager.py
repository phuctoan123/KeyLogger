"""Tests for core.alert_manager module."""

import unittest

from core.alert_manager import AlertManager


class TestAlertManager(unittest.TestCase):
    """Test keyword alert detection."""

    def setUp(self):
        self._mgr = AlertManager(["drug", "porn"])

    def test_no_alert_on_normal_text(self):
        for ch in "hello world":
            result = self._mgr.feed(ch)
            self.assertIsNone(result)

    def test_alert_on_keyword(self):
        result = None
        for ch in "drug":
            result = self._mgr.feed(ch)
        self.assertIsNotNone(result)
        self.assertEqual(result["keyword"], "drug")

    def test_alert_on_second_keyword(self):
        result = None
        for ch in "some porn":
            result = self._mgr.feed(ch)
        self.assertIsNotNone(result)
        self.assertEqual(result["keyword"], "porn")

    def test_backspace_removes_char(self):
        for ch in "dru":
            self._mgr.feed(ch)
        self._mgr.feed("BACKSPACE")
        result = self._mgr.feed("g")
        self.assertIsNone(result)

    def test_alerts_list(self):
        for ch in "drug":
            self._mgr.feed(ch)
        self.assertEqual(len(self._mgr.alerts), 1)

    def test_clear_alerts(self):
        for ch in "drug":
            self._mgr.feed(ch)
        self._mgr.clear_alerts()
        self.assertEqual(len(self._mgr.alerts), 0)

    def test_update_keywords(self):
        self._mgr.keywords = ["test"]
        result = None
        for ch in "test":
            result = self._mgr.feed(ch)
        self.assertIsNotNone(result)
        self.assertEqual(result["keyword"], "test")

    def test_case_insensitive(self):
        result = None
        for ch in "DRUG":
            result = self._mgr.feed(ch)
        self.assertIsNotNone(result)


if __name__ == "__main__":
    unittest.main()
