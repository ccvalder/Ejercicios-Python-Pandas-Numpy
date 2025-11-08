#Serie Fibonacci: Crea un programa que calcule y visualice los elementos de la serie de Fibonacci. Esta serie se define de la siguiente manera:
#Fibonacci(0) = 0 
#Fibonacci(1) = 1 
#Fibonacci( n) = Fibonacci(n-1) + Fibonacci(n-2) 
#El usuario tan sólo introducirá el número de elementos que quiere visualizar.

num_elementos = int(input("Ingrese el número de elementos de la serie Fibonacci: "))
fibonacci = []
for i in range(num_elementos):
    if i == 0:
        fibonacci.append(0)
    elif i == 1:
        fibonacci.append(1)
    else:
        siguiente_elemento = fibonacci[i - 1] + fibonacci[i - 2]
        fibonacci.append(siguiente_elemento)
for elemento in fibonacci:
    print(elemento)