#Letra en frase: Escribir un programa en el que se pregunte al usuario por una frase y una letra, y muestre por pantalla el número de veces que aparece la letra en la frase.

frase = input("Ingrese una frase: ")
letra = input("Ingrese una letra: ")    

frase = frase.lower()
letra = letra.lower()

contador = 0
for char in frase:
    if char == letra:
        contador += 1
print(f"La letra '{letra}' aparece {contador} veces en la frase.")