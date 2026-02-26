# programa que inicializa lista con 10 valores aleatorios(del 1 al 10)
# y despues muestra en pantalla cada elemento de la lista junto a su
# cuadrado y su cubo

'''El programa realiza la seleccion de 10 numeros aleatorios en una lista y arroja sus cuadrados y cubos '''

print("El programa realiza la seleccion de 10 numeros aleatorios en una lista y arroja sus cuadrados y sus cubos")
print("**********************************************************************************************************")
print("")
# mandamos a importar la libreria random con import
import random

lista_aleatorios = []
lista_cuadrados = []
lista_deCubos = []
for i in range (1,11):
    num_aleatorio = random.randint(1,10)
    lista_aleatorios.append(num_aleatorio)
    
    num_cuadrados = num_aleatorio**2
    lista_cuadrados.append(num_cuadrados)
    
    num_deCubos = num_aleatorio**3
    lista_deCubos.append(num_deCubos)
    

print("La lista de nums aleatorios : ", lista_aleatorios); print("Lista de cuadrados : ", lista_cuadrados)
print("La lista de nums al Cubo: ", lista_deCubos); 



