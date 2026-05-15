"""Main dashboard window for parental monitoring."""

from datetime import datetime, timezone

from PyQt5.QtCore import Qt, pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from config import Config
from core.alert_manager import AlertManager
from core.log_manager import LogManager


class MainWindow(QMainWindow):
    """Parent dashboard — view logs, alerts, and manage settings."""

    alert_signal = pyqtSignal(dict)

    def __init__(self, config: Config, log_manager: LogManager,
                 alert_manager: AlertManager, parent=None):
        super().__init__(parent)
        self._config = config
        self._log_mgr = log_manager
        self._alert_mgr = alert_manager
        self.alert_signal.connect(self._on_alert)
        self._setup_ui()
        self._refresh_dates()

    def _setup_ui(self):
        self.setWindowTitle("Parent Monitor - Dashboard")
        self.setMinimumSize(800, 550)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Toolbar
        toolbar = QHBoxLayout()
        toolbar.addWidget(QLabel("Ngay:"))
        self._date_combo = QComboBox()
        self._date_combo.setMinimumWidth(140)
        self._date_combo.currentTextChanged.connect(self._on_date_changed)
        toolbar.addWidget(self._date_combo)

        self._refresh_btn = QPushButton("Lam moi")
        self._refresh_btn.clicked.connect(self._refresh_dates)
        toolbar.addWidget(self._refresh_btn)

        toolbar.addWidget(QLabel("Tim kiem:"))
        self._search_input = QLineEdit()
        self._search_input.setPlaceholderText("Nhap tu khoa...")
        self._search_input.textChanged.connect(self._on_search)
        toolbar.addWidget(self._search_input)

        toolbar.addStretch()

        self._status_label = QLabel("Trang thai: Dang giam sat")
        self._status_label.setStyleSheet("color: green; font-weight: bold;")
        toolbar.addWidget(self._status_label)

        layout.addLayout(toolbar)

        # Splitter: log text + alerts table
        splitter = QSplitter(Qt.Vertical)

        # Log text area
        log_widget = QWidget()
        log_layout = QVBoxLayout(log_widget)
        log_layout.setContentsMargins(0, 0, 0, 0)
        log_layout.addWidget(QLabel("Noi dung go phim:"))
        self._log_text = QTextEdit()
        self._log_text.setReadOnly(True)
        self._log_text.setStyleSheet("font-family: monospace; font-size: 13px;")
        log_layout.addWidget(self._log_text)
        splitter.addWidget(log_widget)

        # Alerts table
        alert_widget = QWidget()
        alert_layout = QVBoxLayout(alert_widget)
        alert_layout.setContentsMargins(0, 0, 0, 0)
        alert_layout.addWidget(QLabel("Canh bao tu khoa:"))
        self._alert_table = QTableWidget(0, 3)
        self._alert_table.setHorizontalHeaderLabels(
            ["Thoi gian", "Tu khoa", "Ngu canh"]
        )
        self._alert_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )
        alert_layout.addWidget(self._alert_table)
        splitter.addWidget(alert_widget)

        splitter.setSizes([350, 150])
        layout.addWidget(splitter)

        # Bottom bar
        bottom = QHBoxLayout()
        self._entry_count_label = QLabel("Tong: 0 phim")
        bottom.addWidget(self._entry_count_label)
        bottom.addStretch()

        delete_btn = QPushButton("Xoa log ngay nay")
        delete_btn.clicked.connect(self._on_delete_log)
        bottom.addWidget(delete_btn)
        layout.addLayout(bottom)

    def _refresh_dates(self):
        self._date_combo.blockSignals(True)
        self._date_combo.clear()
        dates = self._log_mgr.available_dates()
        if not dates:
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            dates = [today]
        self._date_combo.addItems(dates)
        self._date_combo.blockSignals(False)
        self._load_log()

    def _on_date_changed(self, date: str):
        self._load_log()

    def _load_log(self):
        date = self._date_combo.currentText()
        if not date:
            return
        text = self._log_mgr.read_text(date)
        entries = self._log_mgr.read_entries(date)
        self._log_text.setPlainText(text if text else "(Khong co du lieu)")
        self._entry_count_label.setText(f"Tong: {len(entries)} phim")
        self._refresh_alerts()

    def _on_search(self, query: str):
        date = self._date_combo.currentText()
        if not date:
            return
        text = self._log_mgr.read_text(date)
        if query:
            cursor = self._log_text.document().find(query)
            if not cursor.isNull():
                self._log_text.setTextCursor(cursor)
        else:
            self._log_text.setPlainText(text)

    def _refresh_alerts(self):
        alerts = self._alert_mgr.alerts
        self._alert_table.setRowCount(len(alerts))
        for i, alert in enumerate(alerts):
            self._alert_table.setItem(
                i, 0, QTableWidgetItem(alert.get("timestamp", ""))
            )
            self._alert_table.setItem(
                i, 1, QTableWidgetItem(alert.get("keyword", ""))
            )
            self._alert_table.setItem(
                i, 2, QTableWidgetItem(alert.get("context", ""))
            )

    def _on_delete_log(self):
        date = self._date_combo.currentText()
        if not date:
            return
        reply = QMessageBox.question(
            self, "Xac nhan",
            f"Ban co chac muon xoa log ngay {date}?",
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self._log_mgr.delete_logs(date)
            self._refresh_dates()

    @pyqtSlot(dict)
    def _on_alert(self, alert: dict):
        self._refresh_alerts()

    def update_status(self, active: bool):
        if active:
            self._status_label.setText("Trang thai: Dang giam sat")
            self._status_label.setStyleSheet("color: green; font-weight: bold;")
        else:
            self._status_label.setText("Trang thai: Tam dung")
            self._status_label.setStyleSheet("color: red; font-weight: bold;")
