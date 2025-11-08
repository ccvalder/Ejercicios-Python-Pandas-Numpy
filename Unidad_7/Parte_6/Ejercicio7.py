#Conversor de Temperatura: Escribe un programa que permita convertir temperaturas entre Celsius y Fahrenheit. El programa debe mostrar un menú con las opciones: convertir de Celsius a Fahrenheit, convertir de Fahrenheit a Celsius y salir.

def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32
def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9
def mostrar_menu():
    print("\nMenú de opciones:")
    print("1. Convertir de Celsius a Fahrenheit")
    print("2. Convertir de Fahrenheit a Celsius")
    print("3. Salir")
while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")
    if opcion == "1":
        celsius = float(input("Ingrese la temperatura en Celsius: "))
        fahrenheit = celsius_a_fahrenheit(celsius)
        print(f"{celsius}°C son {fahrenheit}°F")
    elif opcion == "2":
        fahrenheit = float(input("Ingrese la temperatura en Fahrenheit: "))
        celsius = fahrenheit_a_celsius(fahrenheit)
        print(f"{fahrenheit}°F son {celsius}°C")
    elif opcion == "3":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Por favor, intente de nuevo.")
        