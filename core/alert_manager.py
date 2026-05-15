"""Keyword alert manager — detects dangerous keywords in keystroke buffer."""

from datetime import datetime, timezone


class AlertManager:
    """Monitors a rolling text buffer for configured alert keywords."""

    def __init__(self, keywords: list[str], buffer_size: int = 500):
        self._keywords = [kw.lower() for kw in keywords]
        self._buffer_size = buffer_size
        self._buffer = ""
        self._alerts: list[dict] = []

    @property
    def keywords(self) -> list[str]:
        return list(self._keywords)

    @keywords.setter
    def keywords(self, keywords: list[str]):
        self._keywords = [kw.lower() for kw in keywords]

    @property
    def alerts(self) -> list[dict]:
        return list(self._alerts)

    def feed(self, char: str) -> dict | None:
        """Feed a character into the buffer and check for keyword matches.

        Returns:
            dict with alert info if a keyword was detected, else None.
        """
        if char == "BACKSPACE":
            self._buffer = self._buffer[:-1]
            return None

        self._buffer += char.lower()
        if len(self._buffer) > self._buffer_size:
            self._buffer = self._buffer[-self._buffer_size:]

        for keyword in self._keywords:
            if self._buffer.endswith(keyword):
                alert = {
                    "keyword": keyword,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "context": self._buffer[-50:],
                }
                self._alerts.append(alert)
                return alert
        return None

    def clear_alerts(self):
        self._alerts.clear()

    def clear_buffer(self):
        self._buffer = ""
