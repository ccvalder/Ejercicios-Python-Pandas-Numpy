#Cesta de compras: Escribir un programa que cree un diccionario simulando una cesta de la compra. El programa debe preguntar el artículo y su precio y añadir el par al diccionario, hasta que el usuario decida terminar ingresando la palabra “FIN”. Después se debe mostrar por pantalla la lista de la compra y el coste total, de la siguiente manera

#Articulo 1         Valor
#Articulo 2         Valor
#Articulo 3         Valor
#TOTAL        VALOR

cesta_compra = {}
while True:
    articulo = input("Ingrese el nombre del artículo (o 'FIN' para finalizar): ")
    if articulo.upper() == "FIN":
        break
    try:
        precio = float(input(f"Ingrese el precio de {articulo}: "))
        cesta_compra[articulo] = precio
    except ValueError:
        print("Por favor, ingrese un valor numérico válido para el precio.")
total = 0
print("\nLista de la compra:")
for articulo, precio in cesta_compra.items():
    print(f"{articulo}\t{precio}")
    total += precio
print(f"\nTOTAL\t{total}")

