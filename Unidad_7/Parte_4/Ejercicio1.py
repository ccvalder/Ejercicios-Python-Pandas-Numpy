#Realizar un programa que pida al usuario digitar un día de la semana

#Si es lunes, sábado o domingo imprimir el día de la semana y un mensaje
#Si es viernes imprima el día de la semana y “Ya vemos cerca el fin de semana”
#De lo contrario imprima “Avancemos que ya es”, día de la semana

dia = input("Ingrese un día de la semana: ").strip().lower()
if dia == 'lunes':
    print("Es lunes. ¡Buen día!")
elif dia == 'sábado' or dia == 'domingo':
    print(f"Es {dia.capitalize().lower()}. ¡Buen día!")
elif dia == 'viernes':
    print("Es viernes. Ya vemos cerca el fin de semana.")
else:
    print(f"Avancemos que ya es {dia.capitalize().lower()}.")
