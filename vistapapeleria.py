class VistaPapeleria:
    def mostrar_menu():
        print("==========PAPELERIA INSTITUTO==========")
        print("1. Registrar artículo")
        print("2. Mostrar artículos")
        print("3. Vender")
        print("4. Buscar por nombre")
        print("5. Anular venta")
        print("6. Mostrar ventana ")
        print("7. Reporte General")
        print("8.Salir")
    mostrar_menu()

    def pedir_opcion(self):
        return input("Por favor escoja una opción del 1 al 8:")

    def validar_opcion(self, mensaje):
        while True:
            valor= input(mensaje).strip()
            try:
                return int(valor)
            except ValueError:
                print("Ingrese un número válido")

    #def pedir_datos_articulos(self):