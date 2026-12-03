class Venta:
    def __init__(self, numero: int, codigo_articulo: int, cantidad: int, total: float, fecha: str, estado: str = "activa"):
        self.numero = int(numero)
        self.codigo_articulo = int(codigo_articulo)
        self.cantidad = int(cantidad)
        self.total = float(total)
        self.fecha = fecha
        self.estado = estado

    def a_linea(self) -> str:
        return f"{self.numero},{self.codigo_articulo},{self.cantidad},{self.total:.2f},{self.fecha},{self.estado}"

    def desde_linea(linea: str) -> "Venta":
        partes = linea.strip().split(",")
        return Venta(
            int(partes[0]),
            int(partes[1]),
            int(partes[2]),
            float(partes[3]),
            partes[4],
            partes[5]
        )