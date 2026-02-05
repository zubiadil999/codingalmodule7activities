import turtle

star = turtle.Turtle()
star.color("red", "yellow")
star.begin_fill()

for i in range(5):
    star.forward(150)
    star.right(144)

star.end_fill()
turtle.done()
