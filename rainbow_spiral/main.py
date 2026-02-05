import turtle
import colorsys

# setup screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Rainbow Spiral")

# create turtle
t = turtle.Turtle()
t.speed(0)
turtle.colormode(255)

# generate rainbow colors
colors = []
for i in range(36):
    color = colorsys.hsv_to_rgb(i/36, 1, 1)  # HSV to RGB
    colors.append(tuple(int(c*255) for c in color))

# draw spiral
for i in range(360):
    t.pencolor(colors[i % 36])
    t.forward(i * 2)
    t.right(59)

turtle.done()
