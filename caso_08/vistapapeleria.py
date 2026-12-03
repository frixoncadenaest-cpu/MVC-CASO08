class VistaPapeleria:
    def mostrar_menu(self) -> str:
        print("\n========== PAPELERÍA INSTITUTO ==========")
        print("1. Registrar artículo")
        print("2. Mostrar artículos")
        print("3. Vender")
        print("4. Buscar por nombre")
        print("5. Anular venta")
        print("6. Mostrar ventas")
        print("7. Reporte General")
        print("8. Salir (guarda los archivos)")
        return input("Por favor escoja una opción del 1 al 8: ").strip()

    def _pedir_entero(self, mensaje: str) -> int:
        while True:
            valor = input(mensaje).strip()
            try:
                return int(valor)
            except ValueError:
                print("Ingrese un número válido.")

    def _pedir_decimal(self, mensaje: str) -> float:
        while True:
            valor = input(mensaje).strip().replace(",", ".")
            try:
                return float(valor)
            except ValueError:
                print("Ingrese un monto numérico válido.")

    def pedir_datos_articulo(self) -> tuple[str, float, int]:
        nombre = input("Nombre del artículo: ")
        precio = self._pedir_decimal("Precio ($): ")
        stock = self._pedir_entero("Stock inicial: ")
        return nombre, precio, stock

    def pedir_datos_venta(self) -> tuple[int, int]:
        codigo = self._pedir_entero("Código del artículo: ")
        cantidad = self._pedir_entero("Cantidad a vender: ")
        return codigo, cantidad

    def pedir_texto_busqueda(self) -> str:
        return input("Ingrese nombre o palabra a buscar: ")

    def pedir_numero_venta(self) -> int:
        return self._pedir_entero("Número de venta a anular: ")

    def mostrar_articulos(self, articulos: list):
        if not articulos:
            print("No hay artículos registrados.")
            return
        print(f"\n{'Cód':<5} {'Nombre':<25} {'Precio':>8} {'Stock':>7}")
        print("-" * 48)
        for a in articulos:
            print(f"{a.codigo:<5} {a.nombre:<25} ${a.precio:>7.2f} {a.stock:>7}")

    def mostrar_ventas(self, ventas: list):
        if not ventas:
            print("No hay ventas registradas.")
            return
        print(f"\n{'N.º':<5} {'Art.':<6} {'Cant.':<6} {'Total':>9} {'Fecha':<18} {'Estado':<10}")
        print("-" * 58)
        for v in ventas:
            print(f"{v.numero:<5} {v.codigo_articulo:<6} {v.cantidad:<6} ${v.total:>8.2f} {v.fecha:<18} {v.estado:<10}")

    def mostrar_reporte(self, datos: dict):
        print("\n=== REPORTE GENERAL ===")
        self.mostrar_articulos(datos["articulos"])
        print(f"\nUnidades totales en stock: {datos['total_unidades']}")
        print(f"Ventas activas: {datos['ventas_activas']} | Ventas anuladas: {datos['ventas_anuladas']}")
        print(f"Total vendido: ${datos['total_vendido']:.2f}")
        print("Artículos con stock menor a 5:", end=" ")
        if datos["stock_bajo"]:
            print(", ".join(f"{a.nombre} ({a.stock})" for a in datos["stock_bajo"]))
        else:
            print("Ninguno")

    def mostrar_mensaje(self, mensaje: str):
        print(f">> {mensaje}")

    def mostrar_error(self, error: str):
        print(f"Error: {error}")


class VistaCompacta(VistaPapeleria):
    def mostrar_menu(self) -> str:
        print("\n[1]Reg [2]Artículos [3]Vender [4]Buscar [5]Anular [6]Ventas [7]Reporte [8]Salir")
        return input("Opción: ").strip()

    def mostrar_articulos(self, articulos: list):
        if not articulos:
            print("Sin artículos.")
            return
        for a in articulos:
            print(f"#{a.codigo} {a.nombre} | ${a.precio:.2f} | Stock: {a.stock}")

    def mostrar_ventas(self, ventas: list):
        if not ventas:
            print("Sin ventas.")
            return
        for v in ventas:
            print(f"Venta #{v.numero} (Cód {v.codigo_articulo} x{v.cantidad}) = ${v.total:.2f} [{v.estado}]")