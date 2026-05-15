"""Configuration manager with password-protected access."""

import hashlib
import json
import os
import secrets

DEFAULT_CONFIG = {
    "password_hash": "",
    "password_salt": "",
    "alert_keywords": ["porn", "drug", "suicide", "weapon", "gambling"],
    "log_rotation_days": 30,
    "encryption_key_file": "monitor.key",
    "log_directory": "logs",
    "monitor_active": True,
    "language": "vi",
}

CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "config.json"
)


def _hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), iterations=100_000
    ).hex()


class Config:
    """Application configuration with password protection."""

    def __init__(self, config_path: str = CONFIG_PATH):
        self._path = config_path
        self._data = dict(DEFAULT_CONFIG)
        self._load()

    def _load(self):
        if os.path.exists(self._path):
            try:
                with open(self._path, "r", encoding="utf-8") as f:
                    stored = json.load(f)
                self._data.update(stored)
            except (json.JSONDecodeError, OSError):
                pass

    def save(self):
        with open(self._path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def get(self, key: str, default=None):
        return self._data.get(key, default)

    def set(self, key: str, value):
        self._data[key] = value

    def has_password(self) -> bool:
        return bool(self._data.get("password_hash"))

    def set_password(self, password: str):
        salt = secrets.token_hex(16)
        self._data["password_salt"] = salt
        self._data["password_hash"] = _hash_password(password, salt)
        self.save()

    def verify_password(self, password: str) -> bool:
        salt = self._data.get("password_salt", "")
        expected = self._data.get("password_hash", "")
        if not expected:
            return True
        return _hash_password(password, salt) == expected

    @property
    def alert_keywords(self) -> list[str]:
        return self._data.get("alert_keywords", [])

    @alert_keywords.setter
    def alert_keywords(self, keywords: list[str]):
        self._data["alert_keywords"] = keywords

    @property
    def log_directory(self) -> str:
        return self._data.get("log_directory", "logs")

    @property
    def encryption_key_file(self) -> str:
        return self._data.get("encryption_key_file", "monitor.key")

    @property
    def monitor_active(self) -> bool:
        return self._data.get("monitor_active", True)

    @monitor_active.setter
    def monitor_active(self, value: bool):
        self._data["monitor_active"] = value
