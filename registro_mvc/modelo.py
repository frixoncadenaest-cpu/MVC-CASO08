from pathlib import Path


class Estudiante:
    def __init__(self, nombres, apellidos, cedula, celular, direccion, estado_civil, genero):
        self.nombres = nombres
        self.apellidos = apellidos
        self.cedula = cedula
        self.celular = celular
        self.direccion = direccion
        self.estado_civil = estado_civil
        self.genero = genero

    def a_linea(self) -> str:
        return f"{self.nombres}|{self.apellidos}|{self.cedula}|{self.celular}|{self.direccion}|{self.estado_civil}|{self.genero}"

    @staticmethod
    def desde_linea(linea: str) -> "Estudiante":
        p = linea.strip().split("|")
        return Estudiante(p[0], p[1], p[2], p[3], p[4], p[5], p[6])


class ModeloEstudiantes:
    def __init__(self, archivo: str = "estudiantes.txt"):
        self.archivo = Path(__file__).parent / archivo
        self.estudiantes: list[Estudiante] = []
        self.cargar()

    def validar(self, datos: dict) -> tuple[bool, list[str], list[str]]:
        campos_error = []
        mensajes = []

        if not datos["nombres"]:
            campos_error.append("nombres")
            mensajes.append("Nombres es obligatorio.")
        if not datos["apellidos"]:
            campos_error.append("apellidos")
            mensajes.append("Apellidos es obligatorio.")
        if len(datos["cedula"]) != 10 or not datos["cedula"].isdigit():
            campos_error.append("cedula")
            mensajes.append("La cédula debe tener 10 dígitos.")
        elif any(e.cedula == datos["cedula"] for e in self.estudiantes):
            campos_error.append("cedula")
            mensajes.append("Cédula repetida.")
        if len(datos["celular"]) != 10 or not datos["celular"].isdigit() or not datos["celular"].startswith("09"):
            campos_error.append("celular")
            mensajes.append("El celular debe tener 10 dígitos y empezar con 09.")
        if not datos["direccion"]:
            campos_error.append("direccion")
            mensajes.append("Dirección es obligatoria.")
        if datos["estado_civil"] == "Seleccione..." or not datos["estado_civil"]:
            campos_error.append("estado_civil")
            mensajes.append("Seleccione un estado civil.")
        if not datos["genero"]:
            campos_error.append("genero")
            mensajes.append("Seleccione un género.")
        if not datos["acepta"]:
            campos_error.append("terminos")
            mensajes.append("Debe aceptar los términos y condiciones.")

        return len(campos_error) == 0, campos_error, mensajes

    def registrar(self, est: Estudiante):
        self.estudiantes.append(est)
        self.guardar()

    def eliminar(self, indice: int):
        if 0 <= indice < len(self.estudiantes):
            self.estudiantes.pop(indice)
            self.guardar()

    def guardar(self):
        with self.archivo.open("w", encoding="utf-8") as f:
            for e in self.estudiantes:
                f.write(e.a_linea() + "\n")

    def cargar(self):
        self.estudiantes = []
        if self.archivo.exists():
            with self.archivo.open("r", encoding="utf-8") as f:
                for linea in f:
                    if linea.strip():
                        self.estudiantes.append(Estudiante.desde_linea(linea))