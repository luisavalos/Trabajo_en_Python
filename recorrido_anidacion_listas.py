
## recorrido de  listas anidadas

print("El programa muestra el recorrido elemento a elemento en uuna lista dada anidada")
print("****************************************")
listaAnidada = [[2,6,9],[3,5,8],[4,1,7]]

for i1 in range(len(listaAnidada)):
    for i2 in range(len(listaAnidada[i1])):
        print("[ Elemento externo : ",i1, ", Elemento interno : ", i2,"] ", "Su valor numerico :" , listaAnidada[i1][i2])
