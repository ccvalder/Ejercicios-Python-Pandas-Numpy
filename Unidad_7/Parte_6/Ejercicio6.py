#Registro de Empleados: Crea un programa que permita gestionar el registro de empleados de una empresa. El programa debe tener un menú con las opciones: añadir empleado, mostrar todos los empleados, y salir. Cada empleado debe tener un nombre, un salario y un cargo. Implementa el programa de manera que el usuario pueda realizar múltiples acciones antes de decidir salir.

empleados = []
def mostrar_menu():
    print("\nMenú de opciones:")
    print("1. Añadir empleado")
    print("2. Mostrar todos los empleados")
    print("3. Salir")
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        nombre = input("Ingrese el nombre del empleado: ")
        salario = float(input("Ingrese el salario del empleado: "))
        cargo = input("Ingrese el cargo del empleado: ")
        empleado = {
            "nombre": nombre,
            "salario": salario,
            "cargo": cargo
        }
        empleados.append(empleado)
        print("Empleado añadido correctamente.")
    elif opcion == "2":
        if not empleados:
            print("No hay empleados registrados.")
        else:
            print("\nLista de empleados:")
            for idx, emp in enumerate(empleados, start=1):
                print(f"{idx}. Nombre: {emp['nombre']}, Salario: {emp['salario']}, Cargo: {emp['cargo']}")
    elif opcion == "3":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Por favor, intente de nuevo.")
        