#Par-impar: Solicita al usuario un número entero e imprime si es par o no

numero = int(input("Ingrese un número entero: "))
es_par = numero % 2 == 0
if es_par:
    print("El número ingresado es par.")
else:
    print("El número ingresado es impar.")


numero = int(input("Ingrese un número entero: "))
es_par = numero % 2 == 0
print(f"¿El número es par? {es_par}")


