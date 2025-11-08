#Puntaje final: Se necesita elaborar un algoritmo en Python que solicite al usuario el número de respuestas correctas, incorrectas y en blanco correspondiente a los postulantes y muestre su puntaje final considerando que por cada respuesta correcta, tendrá 3 puntos, respuestas incorrectas tendrá -1 y respuestas en blanco será 0 (cero)

respuestas_correctas = int(input("Ingrese el número de respuestas correctas: "))
respuestas_incorrectas = int(input("Ingrese el número de respuestas incorrectas: "))
respuestas_en_blanco = int(input("Ingrese el número de respuestas en blanco: "))
puntaje_final = (respuestas_correctas * 3) + (respuestas_incorrectas * -1) + (respuestas_en_blanco * 0)
print("El puntaje final es:", puntaje_final)