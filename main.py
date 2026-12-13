import sys
from PySide6.QtWidgets import QApplication
from app.ui import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("ЦДЗ Helper")
    app.setStyle("Fusion")
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
