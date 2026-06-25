import turtle
import time
import random

# Configuración de la pantalla
ventana = turtle.Screen()
ventana.title("Juego de la Viborita")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0) # Apaga las animaciones automáticas para que vaya fluido

# Cabeza de la serpiente
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("green")
cabeza.penup()
cabeza.goto(0,0)
cabeza.direction = "stop"

# Comida
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("red")
comida.penup()
comida.goto(0,100)

# Cuerpo de la serpiente (lista para agregar segmentos)
segmentos = []

# Marcador de puntuación
puntuacion = 0
marcador = turtle.Turtle()
marcador.speed(0)
marcador.color("white")
marcador.penup()
marcador.hideturtle()
marcador.goto(0, 260)
marcador.write("Puntaje: 0", align="center", font=("Courier", 24, "normal"))

# Funciones de movimiento
def arriba():
    if cabeza.direction != "down":
        cabeza.direction = "up"

def abajo():
    if cabeza.direction != "up":
        cabeza.direction = "down"

def izquierda():
    if cabeza.direction != "right":
        cabeza.direction = "left"

def derecha():
    if cabeza.direction != "left":
        cabeza.direction = "right"

def mover():
    if cabeza.direction == "up":
        y = cabeza.ycor()
        cabeza.sety(y + 20)

    if cabeza.direction == "down":
        y = cabeza.ycor()
        cabeza.sety(y - 20)

    if cabeza.direction == "left":
        x = cabeza.xcor()
        cabeza.setx(x - 20)

    if cabeza.direction == "right":
        x = cabeza.xcor()
        cabeza.setx(x + 20)

# Teclado
ventana.listen()
ventana.onkeypress(arriba, "Up")
ventana.onkeypress(abajo, "Down")
ventana.onkeypress(izquierda, "Left")
ventana.onkeypress(derecha, "Right")

# Bucle principal del juego
while True:
    ventana.update()

    # Colisión con los bordes
    if cabeza.xcor() > 290 or cabeza.xcor() < -290 or cabeza.ycor() > 290 or cabeza.ycor() < -290:
        time.sleep(1)
        cabeza.goto(0,0)
        cabeza.direction = "stop"
        
        # Esconder los segmentos del cuerpo viejo
        for segmento in segmentos:
            segmento.goto(1000, 1000)
        segmentos.clear()
        
        # Reiniciar puntuación
        puntuacion = 0
        marcador.clear()
        marcador.write(f"Puntaje: {puntuacion}", align="center", font=("Courier", 24, "normal"))

    # Colisión con la comida
    if cabeza.distance(comida) < 20:
        # Mover la comida a un lugar aleatorio
        x = random.randint(-280, 280) // 20 * 20
        y = random.randint(-280, 280) // 20 * 20
        comida.goto(x, y)

        # Añadir un nuevo segmento al cuerpo
        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("lightgreen")
        nuevo_segmento.penup()
        segmentos.append(nuevo_segmento)

        # Aumentar puntuación
        puntuacion += 10000
        marcador.clear()
        marcador.write(f"Puntaje: {puntuacion}", align="center", font=("Courier", 24, "normal"))

    # Mover el cuerpo de la serpiente (en orden reverso)
    total_seg = len(segmentos)
    for i in range(total_seg - 1, 0, -1):
        x = segmentos[i-1].xcor()
        y = segmentos[i-1].ycor()
        segmentos[i].goto(x, y)

    # Mover el primer segmento a donde estaba la cabeza
    if total_seg > 0:
        x = cabeza.xcor()
        y = cabeza.ycor()
        segmentos[0].goto(x, y)

    mover()

    # Colisión con el propio cuerpo
    for segmento in segmentos:
        if segmento.distance(cabeza) < 20:
            time.sleep(1)
            cabeza.goto(0,0)
            cabeza.direction = "stop"
            
            for seg in segmentos:
                seg.goto(1000, 1000)
            segmentos.clear()
            
            puntuacion = 0
            marcador.clear()
            marcador.write(f"Puntaje: {puntuacion}", align="center", font=("Courier", 24, "normal"))

    time.sleep(0.1) # Controla la velocidad del juego (menor número = más rápido)