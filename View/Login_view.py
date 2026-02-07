from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox
)
from Controller.Auth_controller import login

# login page
class LoginWindow(QWidget):
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("เข้าสู่ระบบ")
        self.user = None

        layout = QVBoxLayout()

        # username and password fields
        layout.addWidget(QLabel("ชื่อบัญชีผู้ใช้"))
        self.username = QLineEdit()
        layout.addWidget(self.username)

        layout.addWidget(QLabel("รหัสผ่าน"))
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password)

        # login button
        btn = QPushButton("เข้าสู่ระบบ")
        btn.clicked.connect(self.handle_login)
        layout.addWidget(btn)

        self.setLayout(layout)

    # handle login
    def handle_login(self):
        user = login(self.username.text(), self.password.text())
        
        # login failed
        if not user:
            QMessageBox.warning(self, "เข้าสู่ระบบ ไม่สำเร็จ", "ชื่อบัญชีผู้ใช้หรือรหัสผ่านไม่ถูกต้อง")
            return

        self.user = user
        self.close()
