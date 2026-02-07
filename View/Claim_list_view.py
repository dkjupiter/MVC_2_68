from PyQt5.QtWidgets import QWidget, QPushButton, QVBoxLayout, QTextEdit
from Controller.Claim_controller import get_claim_list_for_view
from View.Add_claim_view import AddClaimWindow

# claim list page
class ClaimListWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("รายการคำขอเยียวยา")

        layout = QVBoxLayout()

        # claim list display
        self.text = QTextEdit()
        self.text.setReadOnly(True)
        layout.addWidget(self.text)

        # button to add new claim with claimant ID
        btn = QPushButton("ยื่นคำขอใหม่")
        btn.clicked.connect(self.open_add_claim)  
        layout.addWidget(btn)
        
        # button to add new claim without claimant ID
        btn_new = QPushButton("ยื่นคำขอใหม่ (ยังไม่มีรหัสผู้ขอเยียวยา)")
        btn_new.clicked.connect(self.open_add_claim_new)
        layout.addWidget(btn_new)


        self.setLayout(layout)
        self.load_claims()

    # load claims into the text area
    def load_claims(self):
        self.text.clear()
        claims = get_claim_list_for_view()

        # no claims
        if not claims:
            self.text.append("ยังไม่มีคำขอเยียวยา")
            return
        
        # display claims
        for c in claims:
            self.text.append(
                f"รหัสคำขอ: {c['claim_id']} | "
                f"ผู้ยื่น: {c['claimant_name']} ({c['claimant_id']}) | "
                f"วันที่: {c['date']} | "
                f"สถานะ: {c['status']}"
            )

    # open add claim with claimant ID window
    def open_add_claim(self):
        self.add_window = AddClaimWindow(self)
        self.add_window.show()
        
    # open add claim without claimant ID window
    def open_add_claim_new(self):
        from View.Add_claim_new_view import AddClaimNewWindow
        self.new_window = AddClaimNewWindow(self)
        self.new_window.show()
