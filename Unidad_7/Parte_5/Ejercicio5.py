#Triangulo Rectángulo: Escribir un programa que pida al usuario un número entero y muestre por pantalla un triángulo rectángulo como el de más abajo, de altura el número introducido.
#Ingrese un número entero para la altura del triángulo: 
#1
#3 1
#5 3 1
#7 5 3 1
#9 7 5 3 1

altura = int(input("Ingrese un número entero para la altura del triángulo: "))

impar = 1 
fila = []  

while True:
    fila.insert(0, impar)  
    print(" ".join(str(num) for num in fila))  
    
    if impar == altura:  
        break
    
    impar += 2
