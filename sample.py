import turtle
import random
turtle.speed(0)
turtle.bgcolor("black")
colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
fill_colors = ['red', 'yellow', 'green', 'cyan', 'blue', 'magenta']
turtle.fillcolor(random.choice(fill_colors))
turtle.begin_fill()
for i in range(18):
    turtle.pencolor(random.choice(colors))
    for j in range(3):
        turtle.forward(100)
        turtle.left(120)
    turtle.left(20)
turtle.end_fill()
turtle.done()