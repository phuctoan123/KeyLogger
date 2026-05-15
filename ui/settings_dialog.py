"""Settings dialog for configuring the parental monitor."""

from PyQt5.QtWidgets import (
    QCheckBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)

from config import Config


class SettingsDialog(QDialog):
    """Configuration dialog for alert keywords and monitoring options."""

    def __init__(self, config: Config, parent=None):
        super().__init__(parent)
        self._config = config
        self._setup_ui()

    def _setup_ui(self):
        self.setWindowTitle("Cai dat")
        self.setMinimumSize(400, 350)

        layout = QVBoxLayout(self)

        # Monitoring toggle
        self._monitor_cb = QCheckBox("Bat giam sat ban phim")
        self._monitor_cb.setChecked(self._config.monitor_active)
        layout.addWidget(self._monitor_cb)

        # Alert keywords
        layout.addWidget(QLabel("Tu khoa canh bao (moi tu mot dong):"))
        self._keywords_edit = QTextEdit()
        self._keywords_edit.setPlainText(
            "\n".join(self._config.alert_keywords)
        )
        layout.addWidget(self._keywords_edit)

        # Change password
        layout.addWidget(QLabel("Doi mat khau (de trong neu khong doi):"))
        pw_layout = QHBoxLayout()
        self._new_pw = QLineEdit()
        self._new_pw.setEchoMode(QLineEdit.Password)
        self._new_pw.setPlaceholderText("Mat khau moi")
        self._confirm_pw = QLineEdit()
        self._confirm_pw.setEchoMode(QLineEdit.Password)
        self._confirm_pw.setPlaceholderText("Xac nhan")
        pw_layout.addWidget(self._new_pw)
        pw_layout.addWidget(self._confirm_pw)
        layout.addLayout(pw_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        save_btn = QPushButton("Luu")
        save_btn.clicked.connect(self._on_save)
        cancel_btn = QPushButton("Huy")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(save_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

    def _on_save(self):
        # Save monitoring toggle
        self._config.monitor_active = self._monitor_cb.isChecked()

        # Save keywords
        text = self._keywords_edit.toPlainText().strip()
        keywords = [kw.strip() for kw in text.split("\n") if kw.strip()]
        self._config.alert_keywords = keywords

        # Change password if provided
        new_pw = self._new_pw.text()
        if new_pw:
            if new_pw != self._confirm_pw.text():
                QMessageBox.warning(
                    self, "Loi", "Mat khau xac nhan khong khop!"
                )
                return
            self._config.set_password(new_pw)

        self._config.save()
        self.accept()
