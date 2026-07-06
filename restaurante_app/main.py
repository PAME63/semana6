from modelos.platillos import Platillos
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def mostrar_menu():

    print("\n========================================")
    print("      SISTEMA DE GESTIÓN DE RESTAURANTE")
    print("========================================")
    print("1. Registrar platillo")
    print("2. Registrar bebida")
    print("3. Mostrar productos")
    print("4. Salir")
    print("========================================")
 

def registrar_platillo(restaurante):
    print("\n=== REGISTRAR PLATILLO ===")
    nombre = input("Nombre: ")
    correo = input("Correo: ")
    mesa = input("Mesa: ")

    platillo = Platillos(
        nombre,
        correo,
        mesa
    )

    restaurante.registrar_platillos(platillo)


def registrar_bebida(restaurante):
    print("\n=== REGISTRAR BEBIDA ===")

    nombre = input("Nombre: ")
    correo = input("Correo: ")
    colas = input("Colas: ")

    bebida = Bebida(
        nombre,
        correo,
        colas
    )

    restaurante.registrar_bebida(bebida)

{}
def main():
    restaurante = Restaurante()

    while True:

        mostrar_menu()
        opcion = input("Seleccione una opción: ")
       
        if opcion == "1":
            registrar_platillo(restaurante)
       
        elif opcion == "2":
            registrar_bebida(restaurante)

        elif opcion == "3":
            restaurante.mostrar_productos()

        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")
       

if __name__ == "__main__":
    main()