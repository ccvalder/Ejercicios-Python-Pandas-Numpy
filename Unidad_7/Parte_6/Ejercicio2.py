#Apariciones: Realizar un algoritmo que reciba una cadena y devuelva un diccionario con la cantidad de apariciones de cada palabra en la cadena. Por ejemplo, si recibe "Qué lindo día que hace hoy" debe devolver: 'que': 2, 'lindo': 1, 'día': 1, 'hace': 1, 'hoy': 1

frase = input("Ingrese una cadena de texto: ")
palabras = frase.lower().split()    
apariciones = {}
print("\nDiccionario de apariciones: ")

for palabra in palabras:
    if palabra in apariciones:
        apariciones[palabra] += 1
    else:
        apariciones[palabra] = 1
        
for palabra, cantidad in apariciones.items():
    print(f"'{palabra}': {cantidad}")
    
