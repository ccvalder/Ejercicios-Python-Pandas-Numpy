#Inversión: Escribir un programa que pregunte al usuario una cantidad a invertir, el interés anual y el número de años, y muestre por pantalla el capital obtenido en la inversión cada año que dura la inversión.

cantidad_invertir = float(input("Ingrese la cantidad a invertir: "))
interes_anual = float(input("Ingrese el interés anual (%): "))
numero_anios = int(input("Ingrese el número de años: "))
capital = cantidad_invertir
for anio in range(1, numero_anios + 1):
    capital += capital * (interes_anual / 100)
    print(f"Año {anio}: Capital acumulado = {capital:.2f}")

