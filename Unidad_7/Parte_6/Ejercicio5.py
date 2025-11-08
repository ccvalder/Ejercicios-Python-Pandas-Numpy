#Adivinanza: Crea un programa que genere un número aleatorio entre 1 y 10 y permita al usuario intentar adivinarlo. El programa debe dar pistas indicando si el número ingresado es mayor o menor al número secreto. El juego debe continuar hasta que el usuario adivine el número.

import random
numero_secreto = random.randint(1, 10)
intento = None
while intento != numero_secreto:
    intento = int(input(""))
    if intento < numero_secreto:
        print("El número secreto es mayor. Inténtalo de nuevo.")
    elif intento > numero_secreto:
        print("El número secreto es menor. Inténtalo de nuevo.")
    else:
        print("¡Felicidades! ¡Adivinaste!")
        
        
#Opcion inicial

import random
numero_secreto = random.randint(1, 10)
intento = None
while intento != numero_secreto:
    intento = int(input("Adivina el número secreto entre 1 y 10: "))
    if intento < numero_secreto:
        print("El número secreto es mayor. Inténtalo de nuevo.")
    elif intento > numero_secreto:
        print("El número secreto es menor. Inténtalo de nuevo.")
    else:
        print("¡Felicidades! ¡Adivinaste el número secreto!")
