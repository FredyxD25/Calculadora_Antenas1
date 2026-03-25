from interfaz import *
from PyQt6.QtWidgets import QApplication
import sys

sys.stdout.reconfigure(encoding='utf-8')

if __name__ == "__main__":
    objeto_interfaz = QApplication(sys.argv)
    win = interfaz_main()
    win.show()
    sys.exit(objeto_interfaz.exec())