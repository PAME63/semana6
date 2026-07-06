from modelos.productos import Productos

class Bebida(Productos):
    def __init__(self, nombre, correo, colas):
        super().__init__(nombre, correo)
        self.colas = colas

    def mostrar_informacion(self):
        print("\n=== BEBIDA ===")
        print(f"Nombre : {self.nombre}")
        print(f"Correo : {self.obtener_correo()}")
        print(f"Colas  : {self.colas}")