import sys
from PyQt5.QtWidgets import QApplication
from View.Login_view import LoginWindow
from View.Claim_list_view import ClaimListWindow

app = QApplication(sys.argv)

# show login window
login = LoginWindow()
login.show()
app.exec_()

# if login successful, show claim list window
if login.user:
    window = ClaimListWindow()
    window.show()
    sys.exit(app.exec_())
