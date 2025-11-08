#Base de datos de clientes: Escribir un programa que permita gestionar la base de datos de clientes de una empresa. Los clientes se guardarán en un diccionario en el que la clave de cada cliente será su NIT, y el valor será otro diccionario con los datos del cliente (nombre, dirección, teléfono, correo, preferencial), dónde preferencial tendrá el valor True si se trata de un cliente preferencial. El programa debe preguntar al usuario por una opción del siguiente menú: (1) Añadir cliente, (2) Eliminar cliente, (3) Mostrar cliente, (4) Listar todos los clientes, (5) Listar clientes preferenciales, (6) Terminar. En función de la opción elegida el programa tendrá que hacer lo siguiente:

#1.        Preguntar los datos del cliente, crear un diccionario con los datos y añadirlo a la base de datos.
#2.        Preguntar por el NIT del cliente y eliminar sus datos de la base de datos.
#3.        Preguntar por el NIT del cliente y mostrar sus datos.
#4.        Mostrar lista de todos los clientes de la base datos con su NIT y nombre.
#5.        Mostrar la lista de clientes preferenciales de la base de datos con su NIT y nombre.
#6.        Terminar el programa.

base_datos_clientes = {}
def mostrar_menu():
    '''print("\nMenú de opciones:")
    print("1. Añadir cliente")
    print("2. Eliminar cliente")
    print("3. Mostrar cliente")
    print("4. Listar todos los clientes")
    print("5. Listar clientes preferenciales")
    print("6. Terminar")'''
while True:
    
    mostrar_menu()
    opcion = input("")
    if opcion == "1":
        nit = input("")
        nombre = input("")
        direccion = input("")
        telefono = input("")
        correo = input("")
        preferencial_input = input("")
        preferencial = preferencial_input.lower() == 's'
        base_datos_clientes[nit] = {
            "nombre": nombre,
            "dirección": direccion,
            "teléfono": telefono,
            "correo": correo,
            "preferencial": preferencial
        }
        print("Cliente añadido correctamente.")
    elif opcion == "2":
        nit = input("")
        if nit in base_datos_clientes:
            del base_datos_clientes[nit]
            print("Cliente eliminado correctamente.")
        else:
            print("Cliente no encontrado.")
    elif opcion == "3":
        nit = input("")
        if nit in base_datos_clientes:
            cliente = base_datos_clientes[nit]
            print(f"Datos del cliente {nit}:")
            for clave, valor in cliente.items():
                print(f"{clave.capitalize()}: {valor}")
        else:
            print("Cliente no encontrado.")
    elif opcion == "4":
        if not base_datos_clientes:
            print("No hay clientes registrados.")
        else:
            print("Lista de todos los clientes:")
            for nit, datos in base_datos_clientes.items():
                print(f"NIT: {nit}, Nombre: {datos['nombre']}")
    elif opcion == "5":
        print("Lista de clientes preferenciales:")
        encontrados = False
        for nit, datos in base_datos_clientes.items():
            if datos["preferencial"]:
                print(f"NIT: {nit}, Nombre: {datos['nombre']}")
                encontrados = True
        if not encontrados:
            print("No hay clientes preferenciales.")
    elif opcion == "6":
        print("Programa terminado.")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
        


base_datos_clientes = {}
def mostrar_menu():
    '''print("\nMenú de opciones:")
    print("1. Añadir cliente")
    print("2. Eliminar cliente")
    print("3. Mostrar cliente")
    print("4. Listar todos los clientes")
    print("5. Listar clientes preferenciales")
    print("6. Terminar")'''
while True:
    
    mostrar_menu()
    opcion = input("Seleccione una opción (1-6): ")
    if opcion == "1":
        nit = input("Ingrese el NIT del cliente: ")
        nombre = input("Ingrese el nombre del cliente: ")
        direccion = input("Ingrese la dirección del cliente: ")
        telefono = input("Ingrese el teléfono del cliente: ")
        correo = input("Ingrese el correo del cliente: ")
        preferencial_input = input("¿Es un cliente preferencial? (s/n): ")
        preferencial = preferencial_input.lower() == 's'
        base_datos_clientes[nit] = {
            "nombre": nombre,
            "dirección": direccion,
            "teléfono": telefono,
            "correo": correo,
            "preferencial": preferencial
        }
        print("Cliente añadido correctamente.")
    elif opcion == "2":
        nit = input("Ingrese el NIT del cliente a eliminar: ")
        if nit in base_datos_clientes:
            del base_datos_clientes[nit]
            print("Cliente eliminado exitosamente.")
        else:
            print("Cliente no encontrado.")
    elif opcion == "3":
        nit = input("Ingrese el NIT del cliente a mostrar: ")
        if nit in base_datos_clientes:
            cliente = base_datos_clientes[nit]
            print(f"Datos del cliente {nit}:")
            for clave, valor in cliente.items():
                print(f"{clave.capitalize()}: {valor}")
        else:
            print("Cliente no encontrado.")
    elif opcion == "4":
        print("\nLista de todos los clientes:")
        for nit, datos in base_datos_clientes.items():
            print(f"NIT: {nit}, Nombre: {datos['nombre']}")
    elif opcion == "5":
        print("\nLista de clientes preferenciales:")
        for nit, datos in base_datos_clientes.items():
            if datos["preferencial"]:
                print(f"NIT: {nit}, Nombre: {datos['nombre']}")
    elif opcion == "6":
        print("Programa terminado.")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")