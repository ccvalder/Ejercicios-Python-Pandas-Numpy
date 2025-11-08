#Ventas: Realizar un programa que solicite las ventas de 3 productos e imprima: El producto más costoso, el producto más económico y la media de los productos

venta1 = float(input("Ingrese las ventas del producto 1: "))
venta2 = float(input("Ingrese las ventas del producto 2: "))
venta3 = float(input("Ingrese las ventas del producto 3: "))
producto_mas_costoso = max(venta1, venta2, venta3)
producto_mas_economico = min(venta1, venta2, venta3)
media_ventas = (venta1 + venta2 + venta3) / 3
print("Producto más costoso:", producto_mas_costoso,)
print("Producto más económico:", producto_mas_economico)
print("Media de las ventas:", media_ventas)
