"""Password login dialog for parental access."""

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from config import Config


class LoginDialog(QDialog):
    """Dialog requiring parent password before accessing the dashboard."""

    def __init__(self, config: Config, parent=None):
        super().__init__(parent)
        self._config = config
        self._authenticated = False
        self._setup_ui()

    def _setup_ui(self):
        self.setWindowTitle("Parent Monitor - Xac thuc")
        self.setFixedSize(350, 160)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)

        layout = QVBoxLayout(self)

        if self._config.has_password():
            layout.addWidget(QLabel("Nhap mat khau phu huynh:"))
        else:
            layout.addWidget(QLabel("Tao mat khau phu huynh moi:"))

        self._password_input = QLineEdit()
        self._password_input.setEchoMode(QLineEdit.Password)
        self._password_input.returnPressed.connect(self._on_submit)
        layout.addWidget(self._password_input)

        if not self._config.has_password():
            layout.addWidget(QLabel("Xac nhan mat khau:"))
            self._confirm_input = QLineEdit()
            self._confirm_input.setEchoMode(QLineEdit.Password)
            self._confirm_input.returnPressed.connect(self._on_submit)
            layout.addWidget(self._confirm_input)
        else:
            self._confirm_input = None

        btn_layout = QHBoxLayout()
        submit_btn = QPushButton("Xac nhan")
        submit_btn.clicked.connect(self._on_submit)
        cancel_btn = QPushButton("Huy")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(submit_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

    def _on_submit(self):
        password = self._password_input.text()
        if not password:
            QMessageBox.warning(self, "Loi", "Mat khau khong duoc de trong.")
            return

        if self._config.has_password():
            if self._config.verify_password(password):
                self._authenticated = True
                self.accept()
            else:
                QMessageBox.warning(self, "Loi", "Sai mat khau!")
                self._password_input.clear()
        else:
            confirm = self._confirm_input.text() if self._confirm_input else ""
            if password != confirm:
                QMessageBox.warning(
                    self, "Loi", "Mat khau xac nhan khong khop!"
                )
                return
            self._config.set_password(password)
            self._authenticated = True
            self.accept()

    @property
    def authenticated(self) -> bool:
        return self._authenticated
