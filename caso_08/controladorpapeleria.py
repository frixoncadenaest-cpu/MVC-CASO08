from papeleria import Papeleria
from vista_gui import VistaPapeleriaGUI


class ControladorPapeleria:
    def __init__(self, modelo: Papeleria, vista: VistaPapeleriaGUI):
        self.modelo = modelo
        self.vista = vista

        self.vista.btn_registrar.clicked.connect(self.registrar_articulo)
        self.vista.btn_vender.clicked.connect(self.realizar_venta)
        self.vista.btn_anular.clicked.connect(self.anular_venta)
        self.vista.txt_buscar.textChanged.connect(self.buscar_articulo)

        self.refrescar_pantalla()

    def refrescar_pantalla(self):
        self.vista.cargar_tabla_articulos(self.modelo.articulos)
        self.vista.cargar_tabla_ventas(self.modelo.ventas)
        self.vista.actualizar_reporte(self.modelo.reporte())
        siguiente_codigo = max((a.codigo for a in self.modelo.articulos), default=0) + 1
        self.vista.txt_codigo.setText(str(siguiente_codigo))

    def registrar_articulo(self):
        _, nombre, precio, stock = self.vista.obtener_datos_articulo()
        if not nombre or not precio or not stock:
            self.vista.mostrar_error("Complete Nombre, Precio y Stock.")
            return
        try:
            siguiente_codigo = max((a.codigo for a in self.modelo.articulos), default=0) + 1
            art = self.modelo.registrar(siguiente_codigo, nombre, float(precio), int(stock))
            self.modelo.guardar()
            self.vista.limpiar_formulario_articulo()
            self.refrescar_pantalla()
            self.vista.mostrar_info(
                f"Artículo '{art.nombre}' registrado con código {art.codigo}."
            )
        except ValueError as e:
            self.vista.mostrar_error(str(e))

    def realizar_venta(self):
        codigo, cantidad = self.vista.obtener_datos_venta()
        if not codigo or not cantidad:
            self.vista.mostrar_error("Ingrese el código del artículo y la cantidad.")
            return
        try:
            venta = self.modelo.vender(int(codigo), int(cantidad))
            self.modelo.guardar()
            self.vista.limpiar_formulario_venta()
            self.refrescar_pantalla()
            self.vista.mostrar_info(
                f"Venta N.º {venta.numero} registrada. Total: ${venta.total:.2f}"
            )
        except ValueError as e:
            self.vista.mostrar_error(str(e))

    def anular_venta(self):
        numero = self.vista.obtener_numero_venta_seleccionada()
        if numero is None:
            self.vista.mostrar_error("Seleccione primero una venta en la tabla de ventas.")
            return
        if self.vista.confirmar_anulacion(numero):
            try:
                self.modelo.anular(numero)
                self.modelo.guardar()
                self.refrescar_pantalla()
                self.vista.mostrar_info(f"Venta N.º {numero} anulada y stock devuelto.")
            except ValueError as e:
                self.vista.mostrar_error(str(e))

    def buscar_articulo(self):
        texto = self.vista.txt_buscar.text().strip()
        if not texto:
            self.vista.cargar_tabla_articulos(self.modelo.articulos)
        else:
            resultados = self.modelo.buscar(texto)
            self.vista.cargar_tabla_articulos(resultados)