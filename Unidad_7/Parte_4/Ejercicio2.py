#Factorial: Realizar un programa que calcule el factorial de un número que ingrese un usuario, el número debe ser > 0 y < 20, de no ser así, debe pedir el número tantas veces como sea necesario hasta que cumpla la condición. Recuerda usar la librería math

import math
numero = int(input("Ingrese un número mayor que 0 y menor que 20: "))
while numero <= 0 or numero >= 20:
    print("Número inválido. Por favor, ingrese un número entre 1 y 19.")
    numero = int(input("Ingrese un número mayor que 0 y menor que 20 para calcular su factorial: "))
factorial = math.factorial(numero)
print(f"El factorial de {numero} es: {factorial}")
