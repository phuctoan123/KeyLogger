"""Encrypted log manager — stores keystroke data with AES-256 encryption."""

import json
import os
from datetime import datetime, timezone

from cryptography.fernet import Fernet


class LogManager:
    """Manages encrypted keystroke logs organised by date."""

    def __init__(self, log_dir: str, key_file: str):
        self._log_dir = log_dir
        self._key_file = key_file
        self._fernet = Fernet(self._load_or_create_key())
        os.makedirs(self._log_dir, exist_ok=True)

    def _load_or_create_key(self) -> bytes:
        if os.path.exists(self._key_file):
            with open(self._key_file, "rb") as f:
                return f.read()
        key = Fernet.generate_key()
        with open(self._key_file, "wb") as f:
            f.write(key)
        return key

    def _log_path(self, date: str) -> str:
        return os.path.join(self._log_dir, f"{date}.log")

    def _today(self) -> str:
        return datetime.now(timezone.utc).strftime("%Y-%m-%d")

    def append(self, char: str, window_title: str = ""):
        """Append a single keystroke entry to today's encrypted log."""
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "char": char,
            "window": window_title,
        }
        encrypted = self._fernet.encrypt(
            json.dumps(entry, ensure_ascii=False).encode()
        )
        path = self._log_path(self._today())
        with open(path, "ab") as f:
            f.write(encrypted + b"\n")

    def read_entries(self, date: str) -> list[dict]:
        """Decrypt and return all entries for a given date."""
        path = self._log_path(date)
        if not os.path.exists(path):
            return []
        entries: list[dict] = []
        with open(path, "rb") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    decrypted = self._fernet.decrypt(line)
                    entries.append(json.loads(decrypted))
                except Exception:
                    continue
        return entries

    def read_text(self, date: str) -> str:
        """Return the reconstructed plaintext for a given date."""
        entries = self.read_entries(date)
        chars: list[str] = []
        for entry in entries:
            ch = entry.get("char", "")
            if ch == "BACKSPACE":
                if chars:
                    chars.pop()
            else:
                chars.append(ch)
        return "".join(chars)

    def available_dates(self) -> list[str]:
        """Return sorted list of dates that have log files."""
        if not os.path.isdir(self._log_dir):
            return []
        dates = []
        for fname in os.listdir(self._log_dir):
            if fname.endswith(".log"):
                dates.append(fname.removesuffix(".log"))
        dates.sort(reverse=True)
        return dates

    def delete_logs(self, date: str):
        """Delete log file for a specific date."""
        path = self._log_path(date)
        if os.path.exists(path):
            os.remove(path)
