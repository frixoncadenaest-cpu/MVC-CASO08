# main.py
import sys
from PyQt6.QtWidgets import QApplication
from papeleria import Papeleria
from vista_gui import VistaPapeleriaGUI
from controladorpapeleria import ControladorPapeleria

if __name__ == "__main__":
    app = QApplication(sys.argv)

    modelo = Papeleria()
    vista = VistaPapeleriaGUI("ventana_papeleria.ui")
    controlador = ControladorPapeleria(modelo, vista)

    vista.show()
    sys.exit(app.exec())
