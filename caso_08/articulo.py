class Articulo:
    def __init__(self, codigo: int, nombre: str, precio: float, stock: int):
        self.codigo = int(codigo)
        self.nombre = nombre.strip()
        self.precio = float(precio)
        self.stock = int(stock)

    def a_linea(self) -> str:
        return f"{self.codigo},{self.nombre},{self.precio:.2f},{self.stock}"

    def desde_linea(linea: str) -> "Articulo":
        partes = linea.strip().split(",")
        return Articulo(int(partes[0]), partes[1], float(partes[2]), int(partes[3]))