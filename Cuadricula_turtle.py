# programa que usa la libreria turtle, para generar una cuadricula con segmentos coloreados 

import turtle   # importamos la librería turtle dentro de python

# Configura la pantalla
screen = turtle.Screen()
screen.setup(width=800, height=600)  # Tamaño de pantalla 800x600 píxeles
screen.title("Diseño")  # Título de la ventana
screen.bgcolor("blue")  # Color de fondo azul

# Crear el objeto tortuga
tortuga = turtle.Turtle()
tortuga.color("green")  # Elige el color que desees (en este caso, verde)
tortuga.shape("turtle")  # Forma de tortuga

# Parámetros del mallado
tamaño_celda = 40  # Tamaño de cada celda 
num_celdas = 14  # Número de celdas en filas y columnas

# Dibujar las líneas horizontales
for i in range(num_celdas + 1):  # +1 para incluir la última línea
    tortuga.goto(-num_celdas * tamaño_celda // 2, tamaño_celda * (i - num_celdas // 2))
    tortuga.pendown()
    tortuga.forward(num_celdas * tamaño_celda)
    tortuga.penup()

# Dibujar las líneas verticales
tortuga.right(90)  # Girar la tortuga para las líneas verticales
for i in range(num_celdas + 1):
    tortuga.goto(tamaño_celda * (i - num_celdas // 2), num_celdas * tamaño_celda // 2)
    tortuga.pendown()
    tortuga.forward(num_celdas * tamaño_celda)
    tortuga.penup()


# Función para dibujar y rellenar una celda
def colorear_celda(x, y, color):
    tortuga.goto(x, y)  # Ir a la posición de la celda
    tortuga.pendown()
    tortuga.fillcolor(color)
    tortuga.begin_fill()
    for _ in range(4):  # Dibujar un cuadrado
        tortuga.forward(tamaño_celda)
        tortuga.right(90)
    tortuga.end_fill()
    tortuga.penup()



# Aplicar patrón de colores
# Modificar los colores en tono de rosa, rojo y café oscuro
patron = [
    (-120, 160, "black"),  # Coordenadas (x, y) y color
    (-120, 120, "black"),
    (-120, 80, "black"),
    (-120, 40, "black"),
    (-120, 0, "violet"),
    (-120, -40, "black"),
    (-120, -80, "black"),
    (-120, -120, "black"),
    
    (-80, 160, "black"),  # 2da columna en negro
    (-80, 120, "black"),
    (-80, 80, "black"),
    (-80, 40, "black"),
    (-80, 0, "purple"),
    (-80, -40, "black"),
    (-80, -80, "black"),
    (-80, -120, "black"),
    
     (-40, 160, "black"),  # 3ra columna en negro
    (-40, 120, "black"),
    (-40, 80, "black"),
    (-40, 40, "black"),
    (-40, 0, "violet"),
    (-40, -40, "black"),
    (-40, -80, "black"),
    (-40, -120, "black"),
    
    
    (0, 160, "black"),  # 4ta columna en negro
    (0, 120, "black"),
    (0, 80, "black"),
    (0, 40, "black"),
    (0, 0, "black"),
    (0, -40, "black"),
    (0, -80, "black"),
    (0, -120, "black"),
    
    
    (40, 160, "black"),  # 5ta columna en negro
    (40, 120, "black"),
    (40, 80, "black"),
    (40, 40, "black"),
    (40, 0, "black"),
    (40, -40, "black"),
    (40, -80, "black"),
    (40, -120, "black"),
    
    (80, 160, "black"),  # 6ta columna en negro
    (80, 120, "black"),
    (80, 80, "black"),
    (80, 40, "black"),
    (80, 0, "violet"),
    (80, -40, "black"),
    (80, -80, "black"),
    (80, -120, "black"),
    
    
    (120, 160, "black"),  # 7ma columna
    (120, 120, "black"),
    (120, 80, "black"),
    (120, 40, "black"),
    (120, 0, "purple"),
    (120, -40, "black"),
    (120, -80, "black"),
    (120, -120, "black"),
    
    
    
    (160, 160, "black"),  # 8va y ultima columna
    (160, 120, "black"),
    (160, 80, "black"),
    (160, 40, "black"),
    (160, 0, "violet"),
    (160, -40, "black"),
    (160, -80, "black"),
    (160, -120, "black"),
    
    
       
]

for x, y, color in patron:
    colorear_celda(x, y, color)



# (Opcional) Para interactuar con la tortuga
tortuga.forward(100)  # Mover hacia adelante 100 píxeles
tortuga.left(90)  # Girar 90 grados a la izquierda
tortuga.forward(100)  # Mover hacia adelante 100 píxeles

# Mantener la ventana abierta hasta que el usuario la cierre
screen.mainloop()
