"""System tray icon — always visible to indicate monitoring is active."""

from PyQt5.QtCore import pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QPainter, QColor, QFont
from PyQt5.QtWidgets import QAction, QMenu, QSystemTrayIcon


def _create_icon(letter: str = "P", bg_color: str = "#2196F3") -> QIcon:
    """Create a simple colored icon with a letter."""
    pixmap = QPixmap(64, 64)
    pixmap.fill(QColor(bg_color))
    painter = QPainter(pixmap)
    painter.setPen(QColor("white"))
    painter.setFont(QFont("Arial", 36, QFont.Bold))
    painter.drawText(pixmap.rect(), 0x0084, letter)  # AlignCenter
    painter.end()
    return QIcon(pixmap)


class TrayIcon(QSystemTrayIcon):
    """Persistent system tray icon showing monitoring status."""

    open_dashboard = pyqtSignal()
    toggle_monitor = pyqtSignal()
    quit_app = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(_create_icon("P", "#2196F3"), parent)
        self.setToolTip("Parent Monitor - Dang giam sat")
        self._setup_menu()
        self.activated.connect(self._on_activated)

    def _setup_menu(self):
        menu = QMenu()

        self._status_action = QAction("Trang thai: Dang giam sat")
        self._status_action.setEnabled(False)
        menu.addAction(self._status_action)
        menu.addSeparator()

        dashboard_action = QAction("Mo Dashboard")
        dashboard_action.triggered.connect(self.open_dashboard.emit)
        menu.addAction(dashboard_action)

        self._toggle_action = QAction("Tam dung giam sat")
        self._toggle_action.triggered.connect(self.toggle_monitor.emit)
        menu.addAction(self._toggle_action)

        menu.addSeparator()

        quit_action = QAction("Thoat")
        quit_action.triggered.connect(self.quit_app.emit)
        menu.addAction(quit_action)

        self.setContextMenu(menu)

    def _on_activated(self, reason):
        if reason == QSystemTrayIcon.DoubleClick:
            self.open_dashboard.emit()

    def update_status(self, active: bool):
        if active:
            self.setIcon(_create_icon("P", "#2196F3"))
            self.setToolTip("Parent Monitor - Dang giam sat")
            self._status_action.setText("Trang thai: Dang giam sat")
            self._toggle_action.setText("Tam dung giam sat")
        else:
            self.setIcon(_create_icon("P", "#9E9E9E"))
            self.setToolTip("Parent Monitor - Tam dung")
            self._status_action.setText("Trang thai: Tam dung")
            self._toggle_action.setText("Tiep tuc giam sat")
