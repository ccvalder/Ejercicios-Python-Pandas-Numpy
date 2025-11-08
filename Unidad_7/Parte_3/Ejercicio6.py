#Área: Escriba un programa que pregunte primero si se quiere calcular el área de un triangulo (T ó t) o la de un circulo (C ó c). Si contesta que quiere calcular el área de un triangulo solicite base y altura, de lo contrario solicite el radio e imprima el área correspondiente

opcion = input("¿Quiere calcular el área de un triángulo (T) o de un círculo (C)? ").strip().lower()
if opcion == 't':
    base = float(input("Ingrese la base del triángulo: "))
    altura = float(input("Ingrese la altura del triángulo: "))
    area_triangulo = (base * altura) / 2
    print("El área calculada es:", area_triangulo)
elif opcion == 'c':
    radio = float(input("Ingrese el radio del círculo: "))
    area_circulo = 3.1416 * (radio ** 2)
    print("El área calculada es:", area_circulo)
else:
    print("Opción inválida. Por favor, ingrese 'T' para triángulo o 'C' para círculo.")

