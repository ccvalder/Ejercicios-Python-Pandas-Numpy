#Tornillo: Cree un programa que solicite el tamaño de un tornillo e imprima su tamaño de acuerdo a las siguientes condiciones: De 1 cm(incluído) hasta 3 cm(no incluído) es pequeño

#De 3 cm(incluído) hasta 5 cm(no incluído) es mediano
#De 5 cm(incluído) hasta 6.5 cm(no incluído) es grande
#De 6.5cm (incluído) hasta 8.5 cm(no incluído) es muy grande
#De 8.5 cm(incluído) en adelante es gigante

tamaño_tornillo = float(input("Ingrese el tamaño del tornillo en centímetros: "))
if 1 <= tamaño_tornillo < 3:
    print("El tornillo es pequeño.")
elif 3 <= tamaño_tornillo < 5:
    print("El tornillo es mediano.")
elif 5 <= tamaño_tornillo < 6.5:
    print("El tornillo es grande.")
elif 6.5 <= tamaño_tornillo < 8.5:
    print("El tornillo es muy grande.")
elif tamaño_tornillo >= 8.5:
    print("El tornillo es gigante.")
else:
    print("El tamaño del tornillo es inválido.")
