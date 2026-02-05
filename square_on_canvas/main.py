import turtle

# create screen
screen = turtle.Screen()
screen.title("Square on a Canvas")

# create turtle
sq = turtle.Turtle()
sq.speed(3)

# draw square
for i in range(4):
    sq.forward(100)
    sq.right(90)

# keep window open
turtle.done()
