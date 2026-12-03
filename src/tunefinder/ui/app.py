import sys
from PySide6.QtWidgets import QApplication
from .main_window import MainWindow


app = QApplication(sys.argv)

window = MainWindow()
window.show()

with open("src/tunefinder/ui/styles/dark.qss" , "r") as file:
    app.setStyleSheet(file.read())

app.exec()