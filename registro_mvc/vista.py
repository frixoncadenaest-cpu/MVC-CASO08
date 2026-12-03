from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox


class VistaEstudiantes(QMainWindow):
    def __init__(self, archivo_ui: str):
        super().__init__()
        uic.loadUi(archivo_ui, self)

    def obtener_datos(self) -> dict:
        genero = ""
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"

        direccion = (
            self.txt_direccion.toPlainText().strip()
            if hasattr(self.txt_direccion, "toPlainText")
            else self.txt_direccion.text().strip()
        )

        return {
            "nombres": self.txt_nombres.text().strip(),
            "apellidos": self.txt_apellidos.text().strip(),
            "cedula": self.txt_cedula.text().strip(),
            "celular": self.txt_celular.text().strip(),
            "direccion": direccion,
            "estado_civil": self.cmb_estado_civil.currentText(),
            "genero": genero,
            "acepta": self.chk_terminos.isChecked(),
        }

    def marcar_errores(self, campos_error: list[str]):
        mapa = {
            "nombres": self.txt_nombres,
            "apellidos": self.txt_apellidos,
            "cedula": self.txt_cedula,
            "celular": self.txt_celular,
            "direccion": self.txt_direccion,
            "estado_civil": self.cmb_estado_civil,
        }
        estilo_error = "border: 2px solid #DC2626; background-color: #FEF2F2;"
        for clave, widget in mapa.items():
            if clave in campos_error:
                widget.setStyleSheet(estilo_error)
                widget.setProperty("estado", "error")
            else:
                widget.setStyleSheet("")
                widget.setProperty("estado", "")
            widget.style().unpolish(widget)
            widget.style().polish(widget)

    def limpiar_formulario(self):
        self.txt_nombres.clear()
        self.txt_apellidos.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
        self.cmb_estado_civil.setCurrentIndex(0)
        self.rb_masculino.setAutoExclusive(False)
        self.rb_femenino.setAutoExclusive(False)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)
        self.rb_masculino.setAutoExclusive(True)
        self.rb_femenino.setAutoExclusive(True)
        self.chk_terminos.setChecked(False)
        self.marcar_errores([])

    def actualizar_tabla(self, estudiantes: list):
        self.tbl_estudiantes.setRowCount(0)
        for fila, est in enumerate(estudiantes):
            self.tbl_estudiantes.insertRow(fila)
            self.tbl_estudiantes.setItem(fila, 0, QTableWidgetItem(est.nombres))
            self.tbl_estudiantes.setItem(fila, 1, QTableWidgetItem(est.apellidos))
            self.tbl_estudiantes.setItem(fila, 2, QTableWidgetItem(est.cedula))
            self.tbl_estudiantes.setItem(fila, 3, QTableWidgetItem(est.celular))
            self.tbl_estudiantes.setItem(fila, 4, QTableWidgetItem(est.direccion))
            self.tbl_estudiantes.setItem(fila, 5, QTableWidgetItem(est.estado_civil))
            self.tbl_estudiantes.setItem(fila, 6, QTableWidgetItem(est.genero))

    def fila_seleccionada(self) -> int:
        return self.tbl_estudiantes.currentRow()

    def mostrar_info(self, mensaje: str):
        QMessageBox.information(self, "Registro Exitoso", mensaje)

    def mostrar_error(self, mensaje: str):
        QMessageBox.warning(self, "Validación", mensaje)