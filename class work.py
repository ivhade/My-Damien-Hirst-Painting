import turtle

etch_a_sketch = turtle.Turtle()
my_screen = turtle.Screen()

etch_a_sketch.penup()
etch_a_sketch.goto(275,-300)
etch_a_sketch.pendown()
def forwards():
    etch_a_sketch.forward(10)


def backwards():
    etch_a_sketch.backward(10)


def counterclockwise():
    etch_a_sketch.left(10)


def clock_wise():
    etch_a_sketch.right(10)


def clear_drawing():
    etch_a_sketch.clear()
    etch_a_sketch.penup()
    etch_a_sketch.goto(275, -300)


my_screen.listen()
my_screen.onkey(key='w', fun=forwards)
my_screen.onkey(key='s', fun=backwards)
my_screen.onkey(key='a', fun=counterclockwise)
my_screen.onkey(key='d', fun=clock_wise)
my_screen.onkey(key='c', fun=clear_drawing)

my_screen.exitonclick()
