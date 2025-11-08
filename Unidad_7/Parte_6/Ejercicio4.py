#Promedio: Escribe un programa que solicite al usuario ingresar notas de estudiantes. El programa debe permitir al usuario ingresar cuantas notas desee. Cuando el usuario ingrese -1, el programa debe calcular y mostrar el promedio de las notas ingresadas.

notas = []
while True:
    nota = float(input("Ingrese una nota (o -1 para salir): "))
    if nota == -1:
        break
    if 0 <= nota <= 100:
        notas.append(nota)
    else:
        print("No se ingresaron notas.")
if notas:
    promedio = sum(notas) / len(notas)
    print(f"El promedio de las notas es: {promedio}")
else:
    print("No se ingresaron notas.")
    
    