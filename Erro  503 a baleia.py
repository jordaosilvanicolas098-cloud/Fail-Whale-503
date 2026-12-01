
import turtle

# Configuração da tela
tela = turtle.Screen()
tela.title("Fail Whale - Error 503")
tela.bgcolor("#101820")
tela.setup(800, 600)

baleia = turtle.Turtle()
baleia.speed(5)
baleia.pensize(3)

# Título
baleia.penup()
baleia.goto(0, 200)
baleia.color("white")
baleia.write("ERROR 503", align="center",
             font=("Arial", 35, "bold"))

# Corpo da baleia
baleia.goto(-150, -30)
baleia.setheading(-90)
baleia.color("#399bd6")
baleia.pendown()
baleia.begin_fill()

baleia.circle(80, 90)
baleia.forward(160)
baleia.circle(80, 180)
baleia.forward(160)
baleia.circle(80, 90)

baleia.end_fill()

# Cauda
baleia.penup()
baleia.goto(-140, -20)
baleia.pendown()
baleia.begin_fill()

baleia.goto(-210, 65)
baleia.goto(-260, 80)
baleia.goto(-245, 25)
baleia.goto(-270, -10)
baleia.goto(-210, -5)
baleia.goto(-140, -40)
baleia.goto(-140, -20)

baleia.end_fill()

# Olho
baleia.penup()
baleia.goto(115, 5)
baleia.dot(25, "white")
baleia.goto(119, 5)
baleia.dot(12, "black")

# Sorriso
baleia.goto(110, -30)
baleia.setheading(-60)
baleia.color("black")
baleia.pendown()
baleia.circle(25, 120)

# Nadadeira
baleia.penup()
baleia.goto(0, -40)
baleia.color("#2378b4")
baleia.pendown()
baleia.begin_fill()

baleia.goto(-65, -65)
baleia.goto(-35, -100)
baleia.goto(15, -55)
baleia.goto(0, -40)

baleia.end_fill()

# Jato de água
baleia.color("#77cef5")
baleia.pensize(5)

for angulo in (45, 90, 135):
    baleia.penup()
    baleia.goto(90, 65)
    baleia.setheading(angulo)
    baleia.pendown()
    baleia.forward(45)

# Mensagem de erro
baleia.penup()
baleia.goto(0, -180)
baleia.color("white")

baleia.write("Service Unavailable",
             align="center",
             font=("Arial", 22, "bold"))

baleia.goto(0, -220)
baleia.write("Please try again later...",
             align="center",
             font=("Arial", 14, "normal"))

# Finalização
baleia.hideturtle()
turtle.done()





