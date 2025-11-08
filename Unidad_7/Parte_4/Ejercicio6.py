#Nomina: En una empresa trabajan n empleados cuyos sueldos oscilan entre $100 y $500, realizar un programa que lea los sueldos que cobra cada empleado e informe cuántos empleados cobran entre $100 y $300 y cuántos cobran más de $300. Además el programa deberá informar el importe que gasta la empresa en sueldos al personal.

empleados_rango_1 = 0  #$100-$300
empleados_rango_2 = 0  #> $300
gasto_total = 0

cantidad_empleados = int(input("Ingrese la cantidad de empleados: "))

for i in range(cantidad_empleados):
    sueldo = int(input("Ingrese el sueldo del empleado: "))
  
        
    if sueldo >= 100 and sueldo <= 300:
        empleados_rango_1 += 1
    elif sueldo > 300:
        empleados_rango_2 += 1
    gasto_total += sueldo
                
print(f"Empleados que cobran entre $100 y $300: {empleados_rango_1}")
print(f"Empleados que cobran más de $300: {empleados_rango_2}")
print(f"Gasto total en sueldos: {gasto_total}")


