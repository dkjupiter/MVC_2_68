from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox
)
from Controller.Claim_controller import create_claim

# add claim with claimant ID page
class AddClaimWindow(QWidget):
    def __init__(self, parent):
        super().__init__()
        self.parent = parent
        self.setWindowTitle("ยื่นคำขอเยียวยา")

        layout = QVBoxLayout()

        # claimant ID field
        layout.addWidget(QLabel("รหัสผู้ขอเยียวยา"))
        self.claimant_id = QLineEdit()
        layout.addWidget(self.claimant_id)

        # button to submit
        btn = QPushButton("คำนวณเงินเยียวยา")
        btn.clicked.connect(self.handle_submit)
        layout.addWidget(btn)

        self.setLayout(layout)

    # handle submit
    def handle_submit(self):
        # create claim and get result
        result = create_claim(
            self.claimant_id.text()
        )
        
        # show result
        QMessageBox.information(self, "ผลการคำนวณ", result)

        # refresh claim list in parent and close(back to claim list)
        self.parent.load_claims()
        self.close()
