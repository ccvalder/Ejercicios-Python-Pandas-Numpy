#Tablas de multiplicar: Realizar un programa que solicite un número que sea menor a 10(valida que si sea menor a 10) y luego solicite desde que número hasta que número desea ver la tabla de multiplicar por ejm la tabla del 2 desde el 7 hasta el 20, el sistema imprimirá 2*7= ...2*20=...
i=1
numero = int(input("Ingrese un número menor a 10: "))
while numero >= 10: 
    print("Número fuera del rango.")
    numero = int(input("Ingrese un número menor a 10: "))
inicio = int(input("Ingrese desde qué número quiere ver la tabla: "))
fin = int(input("Ingrese hasta qué número quiere ver la tabla: "))
print(f"{numero} * {inicio} = {fin}:")
for i in range(inicio, fin + 1):
    resultado = numero * i
    print(f"{numero} * {i} = {resultado}")



numero_tabla = int(input("Ingrese un número menor a 10: "))
inicio = int(input("Ingrese desde qué número quiere ver la tabla: "))
fin = int(input("Ingrese hasta qué número quiere ver la tabla: "))
     
if numero_tabla < 10:
    for i in range(inicio, fin + 1):
        resultado = numero_tabla * i
        print(f"{numero_tabla} * {i} = {resultado}")
else:
    print("Número fuera del rango.")


