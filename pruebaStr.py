## Haciendo pruebas para listas

cancion = "Esta es la letra de una cancion"

inicioCancion = cancion.startswith("Es") ##Aparece la palabra de inicio en el inicio?
print("Inicia la cancion con la palabra buscada?: ")
print(inicioCancion)
FinCancion = cancion.endswith("cancion") ## Es cancion la ultima palabra de la cadena?
print("Termina la cancion(lista) con la palabra buscada?: " )
print(FinCancion)

HallarPalabra = cancion.find('letra') ## Esta la palabra letra en que sitio?
print("El sitio de la palabra letra está en la posicion : " + str(HallarPalabra)) # sin str error de tipos de datos
print("+++++++++++++++++++++")

HallaeElIndex = cancion.index('la')  # que nos da?

print("Este renglon se parte en otro\n" +"otra linea de texto")

