"""Tests for core.key_convert module."""

import unittest
from unittest.mock import MagicMock

from pynput.keyboard import Key

from core.key_convert import key_to_char


class TestKeyToChar(unittest.TestCase):
    """Test key-to-character conversion."""

    def test_space(self):
        self.assertEqual(key_to_char(Key.space), " ")

    def test_enter(self):
        self.assertEqual(key_to_char(Key.enter), "\n")

    def test_tab(self):
        self.assertEqual(key_to_char(Key.tab), "\t")

    def test_backspace(self):
        self.assertEqual(key_to_char(Key.backspace), "BACKSPACE")

    def test_filtered_keys_return_none(self):
        for k in [Key.ctrl_l, Key.alt_l, Key.shift, Key.caps_lock,
                   Key.f1, Key.f12, Key.cmd, Key.insert, Key.delete,
                   Key.home, Key.end, Key.up, Key.down]:
            self.assertIsNone(key_to_char(k), msg=f"{k} should be filtered")

    def test_regular_char(self):
        key = MagicMock()
        key.vk = None
        key.char = "a"
        self.assertEqual(key_to_char(key), "a")

    def test_numpad_digit(self):
        key = MagicMock()
        key.vk = 97  # Numpad 1
        key.char = None
        self.assertEqual(key_to_char(key), "1")

    def test_numpad_zero(self):
        key = MagicMock()
        key.vk = 96  # Numpad 0
        key.char = None
        self.assertEqual(key_to_char(key), "0")

    def test_numpad_dot(self):
        key = MagicMock()
        key.vk = 110
        key.char = None
        self.assertEqual(key_to_char(key), ".")

    def test_regular_vk_with_char(self):
        key = MagicMock()
        key.vk = 65  # 'A'
        key.char = "A"
        self.assertEqual(key_to_char(key), "A")


if __name__ == "__main__":
    unittest.main()
