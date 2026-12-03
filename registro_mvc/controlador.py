from PyQt6.QtWidgets import QMessageBox
from modelo import Estudiante, ModeloEstudiantes
from vista import VistaEstudiantes


class ControladorEstudiantes:
    def __init__(self, modelo: ModeloEstudiantes, vista: VistaEstudiantes):
        self.modelo = modelo
        self.vista = vista

        self.vista.btn_guardar.clicked.connect(self.guardar_estudiante)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar_formulario)
        if hasattr(self.vista, "btn_eliminar"):
            self.vista.btn_eliminar.clicked.connect(self.eliminar_estudiante)

        self.vista.actualizar_tabla(self.modelo.estudiantes)

    def guardar_estudiante(self):
        datos = self.vista.obtener_datos()
        es_valido, campos_error, mensajes = self.modelo.validar(datos)

        self.vista.marcar_errores(campos_error)
        if not es_valido:
            self.vista.mostrar_error("\n".join(mensajes))
            return

        est = Estudiante(
            datos["nombres"],
            datos["apellidos"],
            datos["cedula"],
            datos["celular"],
            datos["direccion"],
            datos["estado_civil"],
            datos["genero"],
        )
        self.modelo.registrar(est)
        self.vista.actualizar_tabla(self.modelo.estudiantes)
        self.vista.limpiar_formulario()
        self.vista.mostrar_info("Estudiante registrado correctamente.")

    def eliminar_estudiante(self):
        fila = self.vista.fila_seleccionada()
        if fila < 0:
            self.vista.mostrar_error("Seleccione un estudiante de la tabla para eliminar.")
            return
        resp = QMessageBox.question(
            self.vista,
            "Confirmar",
            "¿Desea eliminar el estudiante seleccionado?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if resp == QMessageBox.StandardButton.Yes:
            self.modelo.eliminar(fila)
            self.vista.actualizar_tabla(self.modelo.estudiantes)