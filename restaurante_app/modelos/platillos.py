from modelos.productos import Productos
class Platillos(Productos):

    def __init__(self, nombre, correo, mesa):
        super().__init__(nombre, correo)
        self.mesa = mesa

    def mostrar_informacion(self):
        print("\n=== PLATILLO ===")
        print(f"Nombre  : {self.nombre}")
        print(f"Correo  : {self.obtener_correo()}")
        print(f"Mesa : {self.mesa}")