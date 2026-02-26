
# Programa que invierte los elementos de una cadena , usando listas...

print("Este programa muestra invertidas un conjunto de cadenas , usando listas")

lista_cadenas = list()
for i in range(1,6):
    cadena = input("Digite 5 cadenas para formar la lista: ")
    lista_cadenas.append(cadena)
    
print("Esta es la lista formada : ", lista_cadenas)

lista_nva = lista_cadenas[::-1]
print("Esta es la nueva lista con los elementos invertidos : ", lista_nva)

