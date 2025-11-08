#Múltiplo: Escriba un programa que pida dos números enteros e imprima si el mayor es múltiplo del menor

num1 = int(input("Ingrese el primer número entero: "))
num2 = int(input("Ingrese el segundo número entero: "))

mayor = max(num1, num2)
menor = min(num1, num2)

# La única condición de éxito es:
# 1. Revisa que los números NO sean iguales (num1 != num2)
# 2. Descarta que el menor NO sea cero (menor != 0) (para evitar ZeroDivisionError)
# 3. Valida que el residuo de la división sea 0 (mayor % menor == 0)

if num1 != num2 and menor != 0 and (mayor % menor == 0):
    print(f"{mayor} es múltiplo de {menor}.")
else:
    print("El mayor no es múltiplo del menor.")