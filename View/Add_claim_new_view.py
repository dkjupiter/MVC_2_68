from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox
)
from Controller.Claim_controller import create_claim_new

# add claim without claimant ID page
class AddClaimNewWindow(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.setWindowTitle("ยื่นคำร้องใหม่")

        layout = QVBoxLayout()

        # input fields for new claimant
        layout.addWidget(QLabel("ชื่อ"))
        self.first_name = QLineEdit()
        layout.addWidget(self.first_name)

        layout.addWidget(QLabel("นามสกุล"))
        self.last_name = QLineEdit()
        layout.addWidget(self.last_name)

        layout.addWidget(QLabel("รายได้ต่อเดือน"))
        self.income = QLineEdit()
        layout.addWidget(self.income)

        # button to submit
        btn = QPushButton("บันทึกและคำนวณเงินเยียวยา")
        btn.clicked.connect(self.handle_submit)
        layout.addWidget(btn)

        self.setLayout(layout)

    # handle submit
    def handle_submit(self):
        # create claim and get result
        result = create_claim_new(
            self.first_name.text(),
            self.last_name.text(),
            self.income.text()
        )

        # show result
        QMessageBox.information(self, "ผลการคำนวณ", result)
        
        # refresh claim list in parent and close(back to claim list)
        self.parent.load_claims()
        self.close()
