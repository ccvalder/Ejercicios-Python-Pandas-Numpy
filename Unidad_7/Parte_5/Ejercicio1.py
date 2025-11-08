#Apilable: En la tienda Manaure es tradición exhibir las latas de mermelada apiladas de forma triangular, en la punta del triangulo 1 lata, bajando al siguiente nivel dos latas, al siguiente 3 latas y así sucesivamente, por ejm 6 latas se presentarían 
#
#  *
#* *
#***
#En la tienda tienen grandes problemas  para realizar los pedidos de latas, ya que no todo número de latas se puede apilar triangularmente. Por ejemplo, 8 latas no se pueden apilar. Crea un programa, en el que dado un número natural introducido por el usuario, comprueba si es adecuado o no para apilar 

num_latas = int(input("Ingrese un número natural: "))
nivel = 1
latas_usadas = 0
while latas_usadas < num_latas:
    latas_usadas += nivel
    nivel += 1
if latas_usadas == num_latas:
    print(f"{num_latas} es adecuado para apilar.")
else:
    print(f"{num_latas} no es adecuado para apilar.")
    