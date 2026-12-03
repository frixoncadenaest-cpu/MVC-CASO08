import sys
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from modelo import ModeloEstudiantes
from vista import VistaEstudiantes
from controlador import ControladorEstudiantes

if __name__ == "__main__":
    app = QApplication(sys.argv)
    carpeta = Path(__file__).parent

    archivo_qss = carpeta / "estilo.qss"
    if archivo_qss.exists():
        app.setStyleSheet(archivo_qss.read_text(encoding="utf-8"))

    modelo = ModeloEstudiantes()
    vista = VistaEstudiantes(str(carpeta / "ventanaVisual.ui"))
    controlador = ControladorEstudiantes(modelo, vista)

    vista.show()
    sys.exit(app.exec())
