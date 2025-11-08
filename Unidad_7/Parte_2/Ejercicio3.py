#Verificación contraseña: Solicita al usuario que ingrese una contraseña, verifica si la contraseña tiene al menos 8 caracteres y un número e imprime :Contraseña valida o invalida según sea el caso ytilizando boleeano como respuesta

contraseña = input("Ingrese una contraseña: ")
tiene_numero = any(char.isdigit() for char in contraseña)
if len(contraseña) >= 8 and tiene_numero:
    print("Contraseña válida")
else:
    print("Contraseña inválida")


contraseña = input("Ingrese su contraseña: ")

longitud_valida = len(contraseña) >= 8
tiene_numero = any(c.isdigit() for c in contraseña)
es_valida = longitud_valida and tiene_numero
print(f"¿La contraseña es válida? {es_valida}")