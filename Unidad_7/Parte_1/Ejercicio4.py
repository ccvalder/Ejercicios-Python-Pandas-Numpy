#Horas trabajadas: Escribir un programa que pregunte al usuario por el número de horas trabajadas y el costo por hora. Después muestre en pantalla el pago que le corresponde

horas_trabajadas = float(input("Ingrese el número de horas trabajadas: "))
costo_por_hora = float(input("Ingrese el costo por hora: "))    
pago_total = horas_trabajadas * costo_por_hora
print("El pago que le corresponde es:", pago_total)
