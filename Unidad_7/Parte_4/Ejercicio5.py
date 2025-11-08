#Perfiles de hierro: Una planta que fabrica perfiles de hierro posee un lote de n piezas
#Diseñar un programa que pida ingresar por teclado la cantidad de piezas a procesar e ingrese la longitud de cada perfil, sabiendo que la pieza cuya longitud este comprendida entre 1.20 y 1.30 son aptas. Imprimir la cantidad de piezas del lote que son aptas

cantidad_piezas = int(input("Ingrese la cantidad de piezas a procesar: "))
piezas_aptas = 0
for i in range(cantidad_piezas):
    longitud = float(input(f"Ingrese la longitud de la pieza en metros: "))
    if 1.20 <= longitud <= 1.30:
        piezas_aptas += 1
print("La cantidad de piezas aptas es:", piezas_aptas)
