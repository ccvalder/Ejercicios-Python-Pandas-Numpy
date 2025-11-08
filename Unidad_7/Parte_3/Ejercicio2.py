#Contraseña: Cree un programa que solicite una contraseña por teclado e indique si es correcta o no, si es incorrecta, la solicite nuevamente. La contraseña correcta es: "Ilovepython123"

contraseña_correcta = "Ilovepython123"
while True:
    contraseña = input("Ingrese la contraseña: ")
    if contraseña == contraseña_correcta:
        print("Contraseña correcta. ¡Bienvenido!")
        break
    else:
        print("Contraseña incorrecta. Intente nuevamente.")
