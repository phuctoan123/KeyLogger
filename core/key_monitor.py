"""Transparent keyboard monitor — runs in a background thread."""

import subprocess
import sys
import threading

from pynput.keyboard import Listener

from core.key_convert import key_to_char


def _get_active_window_title() -> str:
    """Return the title of the currently focused window."""
    if sys.platform == "win32":
        try:
            import ctypes
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            length = ctypes.windll.user32.GetWindowTextLengthW(hwnd)
            buf = ctypes.create_unicode_buffer(length + 1)
            ctypes.windll.user32.GetWindowTextW(hwnd, buf, length + 1)
            return buf.value
        except Exception:
            return ""
    else:
        try:
            result = subprocess.run(
                ["xdotool", "getactivewindow", "getwindowname"],
                capture_output=True, text=True, timeout=2,
            )
            return result.stdout.strip() if result.returncode == 0 else ""
        except Exception:
            return ""


class KeyMonitor:
    """Keyboard monitor that emits characters via a callback.

    The monitor runs the pynput listener in a daemon thread so it does
    not block the main (GUI) thread.
    """

    def __init__(self, on_key_callback=None):
        self._callback = on_key_callback
        self._listener: Listener | None = None
        self._thread: threading.Thread | None = None
        self._active = False

    @property
    def is_active(self) -> bool:
        return self._active

    def start(self):
        if self._active:
            return
        self._active = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._active = False
        if self._listener is not None:
            self._listener.stop()
        self._listener = None

    def _run(self):
        with Listener(on_press=self._on_press) as listener:
            self._listener = listener
            listener.join()

    def _on_press(self, key):
        if not self._active:
            return False
        char = key_to_char(key)
        if char is not None and self._callback is not None:
            window = _get_active_window_title()
            self._callback(char, window)
