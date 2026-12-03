from datetime import date
from pathlib import Path
from articulo import Articulo
from venta import Venta


class Papeleria:
    def __init__(
        self,
        archivo_articulos: str = "articulos.txt",
        archivo_ventas: str = "ventas.txt",
    ):
        self.archivo_articulos = Path(archivo_articulos)
        self.archivo_ventas = Path(archivo_ventas)
        self.articulos: list[Articulo] = []
        self.ventas: list[Venta] = []
        self.cargar()

    def buscar_por_codigo(self, codigo: int) -> Articulo | None:
        cod = int(codigo)
        for art in self.articulos:
            if art.codigo == cod:
                return art
        return None

    def buscar_venta(self, numero: int) -> Venta | None:
        num = int(numero)
        for venta in self.ventas:
            if venta.numero == num:
                return venta
        return None

    def registrar(self, codigo: int, nombre: str, precio: float, stock: int) -> Articulo:
        cod_val = int(codigo)
        if cod_val <= 0:
            raise ValueError("el código debe ser mayor que 0.")
        if self.buscar_por_codigo(cod_val) is not None:
            raise ValueError(f"ya existe un artículo con el código {cod_val}.")

        if not nombre or not nombre.strip():
            raise ValueError("el nombre no puede estar vacío.")

        precio_val = float(precio)
        if precio_val <= 0:
            raise ValueError("el precio debe ser mayor que 0.")

        stock_val = int(stock)
        if stock_val <= 0:
            raise ValueError("el stock inicial debe ser mayor que 0.")

        nuevo = Articulo(cod_val, nombre.strip(), precio_val, stock_val)
        self.articulos.append(nuevo)
        return nuevo

    def buscar(self, nombre: str) -> list[Articulo]:
        termino = (nombre or "").strip().lower()
        if not termino:
            return []
        return [art for art in self.articulos if termino in art.nombre.lower()]

    def vender(self, codigo_articulo: int, cantidad: int) -> Venta:
        cant_val = int(cantidad)
        if cant_val <= 0:
            raise ValueError("la cantidad debe ser mayor que 0.")

        articulo = self.buscar_por_codigo(codigo_articulo)
        if articulo is None:
            raise ValueError("no existe ese código.")

        if articulo.stock < cant_val:
            raise ValueError(f"solo hay {articulo.stock} unidades.")

        subtotal = round(articulo.precio * cant_val, 2)
        if subtotal > 20.00:
            total = round(subtotal * 0.95, 2)
        else:
            total = subtotal

        articulo.stock -= cant_val
        numero_venta = len(self.ventas) + 1
        venta = Venta(
            numero=numero_venta,
            codigo_articulo=articulo.codigo,
            cantidad=cant_val,
            total=total,
            fecha=date.today().isoformat(),
            estado="ACTIVA",
        )
        self.ventas.append(venta)
        return venta

    def anular(self, numero_venta: int) -> Venta:
        venta = self.buscar_venta(numero_venta)
        if venta is None:
            raise ValueError(f"no existe la venta N.º {int(numero_venta)}.")

        if venta.estado == "ANULADA":
            raise ValueError("ya está anulada.")

        articulo = self.buscar_por_codigo(venta.codigo_articulo)
        if articulo is not None:
            articulo.stock += venta.cantidad

        venta.estado = "ANULADA"
        return venta

    def reporte(self) -> dict:
        activas = [v for v in self.ventas if v.estado == "ACTIVA"]
        anuladas = [v for v in self.ventas if v.estado == "ANULADA"]
        return {
            "total_articulos": len(self.articulos),
            "unidades_stock": sum(a.stock for a in self.articulos),
            "ventas_activas": len(activas),
            "ventas_anuladas": len(anuladas),
            "total_vendido": round(sum(v.total for v in activas), 2),
            "stock_bajo": [a for a in self.articulos if a.stock < 5],
        }

    def _datos_iniciales(self) -> list[Articulo]:
        return [
            Articulo(1, "Cuaderno universitario", 2.50, 40),
            Articulo(2, "Esfero azul", 0.40, 100),
            Articulo(3, "Resma de papel", 4.75, 12),
        ]

    def cargar(self) -> None:
        self.articulos = []
        self.ventas = []

        if not self.archivo_articulos.exists():
            self.articulos = self._datos_iniciales()
            self.guardar_articulos()
        else:
            with self.archivo_articulos.open("r", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.strip():
                        self.articulos.append(Articulo.desde_linea(linea))

        if not self.archivo_ventas.exists():
            self.guardar_ventas()
        else:
            with self.archivo_ventas.open("r", encoding="utf-8") as archivo:
                for linea in archivo:
                    if linea.strip():
                        self.ventas.append(Venta.desde_linea(linea))

    def guardar_articulos(self) -> None:
        with self.archivo_articulos.open("w", encoding="utf-8") as archivo:
            for art in self.articulos:
                archivo.write(art.a_linea() + "\n")

    def guardar_ventas(self) -> None:
        with self.archivo_ventas.open("w", encoding="utf-8") as archivo:
            for venta in self.ventas:
                archivo.write(venta.a_linea() + "\n")

    def guardar(self) -> None:
        self.guardar_articulos()
        self.guardar_ventas()