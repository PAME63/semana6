class Productos:

    def __init__(self, nombre, mesa):
       
        self.nombre = nombre
        self.__mesa = mesa

    def obtener_nombre(self):
        return self.__nombre

    def cambiar_nombre(self, nuevo_nombre):
        if nuevo_nombre.strip():
            self.__nombre = nuevo_nombre
        else:
            print("Error: El correo no puede estar vacío.")

    def mostrar_informacion(self):
       
        print("\n=== USUARIO ===")
        print(f"Nombre : {self.nombre}")
        print(f"Mesa : {self.__mesa}")