from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox


class VistaPapeleriaGUI(QMainWindow):
    def __init__(self, archivo_ui: str = "ventana_papeleria.ui"):
        super().__init__()
        uic.loadUi(archivo_ui, self)

    def obtener_datos_articulo(self):
        return (
            self.txt_codigo.text().strip(),
            self.txt_nombre.text().strip(),
            self.txt_precio.text().strip(),
            self.txt_stock.text().strip(),
        )

    def limpiar_formulario_articulo(self):
        self.txt_codigo.clear()
        self.txt_nombre.clear()
        self.txt_precio.clear()
        self.txt_stock.clear()

    def obtener_datos_venta(self):
        return (
            self.txt_codigo_venta.text().strip(),
            self.txt_cantidad.text().strip(),
        )

    def limpiar_formulario_venta(self):
        self.txt_codigo_venta.clear()
        self.txt_cantidad.clear()

    def cargar_tabla_articulos(self, articulos: list):
        self.tbl_articulos.setRowCount(0)
        for fila, art in enumerate(articulos):
            self.tbl_articulos.insertRow(fila)
            self.tbl_articulos.setItem(fila, 0, QTableWidgetItem(str(art.codigo)))
            self.tbl_articulos.setItem(fila, 1, QTableWidgetItem(art.nombre))
            self.tbl_articulos.setItem(fila, 2, QTableWidgetItem(f"${art.precio:.2f}"))
            self.tbl_articulos.setItem(fila, 3, QTableWidgetItem(str(art.stock)))

    def cargar_tabla_ventas(self, ventas: list):
        self.tbl_ventas.setRowCount(0)
        for fila, v in enumerate(ventas):
            self.tbl_ventas.insertRow(fila)
            self.tbl_ventas.setItem(fila, 0, QTableWidgetItem(str(v.numero)))
            self.tbl_ventas.setItem(fila, 1, QTableWidgetItem(str(v.codigo_articulo)))
            self.tbl_ventas.setItem(fila, 2, QTableWidgetItem(str(v.cantidad)))
            self.tbl_ventas.setItem(fila, 3, QTableWidgetItem(f"${v.total:.2f}"))
            self.tbl_ventas.setItem(fila, 4, QTableWidgetItem(v.estado))

    def actualizar_reporte(self, datos: dict):
        self.lbl_reporte.setText(
            f"Artículos: {datos['total_articulos']} | "
            f"Stock total: {datos['unidades_stock']} | "
            f"Ventas activas: {datos['ventas_activas']} | "
            f"Total vendido: ${datos['total_vendido']:.2f}"
        )

    def obtener_numero_venta_seleccionada(self):
        fila = self.tbl_ventas.currentRow()
        if fila < 0:
            return None
        return int(self.tbl_ventas.item(fila, 0).text())

    def mostrar_info(self, mensaje: str):
        QMessageBox.information(self, "Información", mensaje)

    def mostrar_error(self, mensaje: str):
        QMessageBox.warning(self, "Validación", mensaje)

    def confirmar_anulacion(self, numero_venta: int) -> bool:
        resp = QMessageBox.question(
            self,
            "Confirmar anulación",
            f"¿Está seguro que desea anular la venta N.º {numero_venta}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        return resp == QMessageBox.StandardButton.Yes