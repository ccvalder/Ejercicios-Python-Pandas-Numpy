#Realizar un programa que solicite al usuario el  valor de cada una de las compras(No sabemos cuántas compras hizo), si ingresa valores negativos no tomarlo en cuenta y volver a pedirlo, que termine cuando se digite el monto=0 e imprima el total de las compras realizadas

total_compras = 0
while True:
    monto = float(input("Ingrese el monto de la compra (0 para finalizar): "))
    if monto < 0:
        print("Monto inválido. Ingrese un valor positivo.")
        continue
    if monto == 0:
        break
    total_compras += monto
print("El total de las compras realizadas es:", total_compras)
