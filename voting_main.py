"""
Sources:
How to use QTextBrowser: https://www.tutorialspoint.com/pyqt/pyqt_qtextbrowser.htm
How to use QComboBox: https://www.pythonguis.com/docs/qcombobox/
"""

import sys
from PySide6.QtWidgets import QApplication, QWidget
from voting_gui import Ui_Form
import voting_logic as logic  

class VotingApp(QWidget):
    """Main window application"""
    def __init__(mod_var)-> None:
        QWidget.__init__(mod_var)

        mod_var.ui = Ui_Form()
        mod_var.ui.setupUi(mod_var)
        
        
        mod_var.ui.comboBox.clear()
        mod_var.ui.comboBox.addItems(["Cam Brady","Marty Higgins","Susan Morrow","Elena Roth"])

        mod_var.setWindowTitle("Voting App")

        
        mod_var.ui.pushButton_2.clicked.connect(mod_var.add_vote)  
        mod_var.ui.pushButton.clicked.connect(mod_var.clear_votes)  

    def add_vote(mod_var)->None:
        """Add vote to total"""
        logic.add_vote(mod_var)
        logic.view_results(mod_var)

    def clear_votes(mod_var)-> None:
        """Clear and reset votes"""
        logic.reset_votes(mod_var)
        logic.view_results(mod_var)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VotingApp()
    window.show()
    sys.exit(app.exec())