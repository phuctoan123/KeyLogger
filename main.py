"""Parent Monitor — transparent parental control keyboard monitor.

This application monitors keyboard activity with full transparency:
- System tray icon is always visible
- Password-protected parent dashboard
- Encrypted log storage (AES-256)
- Configurable keyword alerts
"""

import os
import sys

from PyQt5.QtWidgets import QApplication, QMessageBox

from config import Config
from core.alert_manager import AlertManager
from core.key_monitor import KeyMonitor
from core.log_manager import LogManager
from ui.login_dialog import LoginDialog
from ui.main_window import MainWindow
from ui.settings_dialog import SettingsDialog
from ui.tray_icon import TrayIcon

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class ParentMonitorApp:
    """Application controller — wires together all components."""

    def __init__(self):
        self._app = QApplication(sys.argv)
        self._app.setQuitOnLastWindowClosed(False)

        self._config = Config()
        self._log_mgr = LogManager(
            log_dir=os.path.join(BASE_DIR, self._config.log_directory),
            key_file=os.path.join(BASE_DIR, self._config.encryption_key_file),
        )
        self._alert_mgr = AlertManager(self._config.alert_keywords)
        self._monitor = KeyMonitor(on_key_callback=self._on_keystroke)

        self._dashboard: MainWindow | None = None
        self._tray = TrayIcon()
        self._tray.open_dashboard.connect(self._show_dashboard)
        self._tray.toggle_monitor.connect(self._toggle_monitor)
        self._tray.quit_app.connect(self._quit)
        self._tray.show()

    def _on_keystroke(self, char: str, window_title: str):
        self._log_mgr.append(char, window_title)
        alert = self._alert_mgr.feed(char)
        if alert and self._dashboard is not None:
            self._dashboard.alert_signal.emit(alert)

    def _show_dashboard(self):
        dialog = LoginDialog(self._config)
        if dialog.exec_() and dialog.authenticated:
            if self._dashboard is None:
                self._dashboard = MainWindow(
                    self._config, self._log_mgr, self._alert_mgr
                )
            self._dashboard._refresh_dates()
            self._dashboard.show()
            self._dashboard.raise_()

    def _toggle_monitor(self):
        if self._monitor.is_active:
            self._monitor.stop()
            self._config.monitor_active = False
        else:
            self._monitor.start()
            self._config.monitor_active = True
        self._config.save()
        self._tray.update_status(self._monitor.is_active)
        if self._dashboard is not None:
            self._dashboard.update_status(self._monitor.is_active)

    def _quit(self):
        dialog = LoginDialog(self._config)
        if dialog.exec_() and dialog.authenticated:
            self._monitor.stop()
            self._app.quit()

    def run(self) -> int:
        if self._config.monitor_active:
            self._monitor.start()
        self._tray.update_status(self._monitor.is_active)

        self._tray.showMessage(
            "Parent Monitor",
            "Ung dung dang chay. Nhan dup vao bieu tuong de mo Dashboard.",
            TrayIcon.Information,
            3000,
        )

        return self._app.exec_()


def main():
    app = ParentMonitorApp()
    sys.exit(app.run())


if __name__ == "__main__":
    main()
