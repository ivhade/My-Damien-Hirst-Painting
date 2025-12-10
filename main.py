import turtle
import random

my_painting = turtle.Turtle()
turtle.colormode(255)
my_painting.speed(0)
my_painting.hideturtle()

my_screen = turtle.Screen()
my_screen.bgcolor('black')

colour_list = [(137, 90, 42), (254, 254, 254), (205, 152, 15), (201, 154, 86), (235, 213, 4), (134, 66, 82),
               (122, 32, 64), (240, 209, 38), (92, 12, 33), (89, 33, 12), (251, 254, 253), (103, 68, 17), (113, 44, 32),
               (253, 248, 251), (77, 113, 94), (179, 134, 144), (172, 97, 119), (115, 182, 156), (58, 171, 148),
               (169, 108, 96), (126, 170, 181), (249, 250, 253), (74, 97, 105), (59, 165, 172), (225, 169, 179),
               (146, 215, 170), (224, 175, 167), (22, 47, 37), (29, 48, 59), (139, 211, 219)]


def drawing():
    for _ in range(10):
        # to fill an object, you need to begin fill, end fill and use fill colour to change the solour as seen below
        my_painting.begin_fill()
        my_painting.fillcolor(random.choice(colour_list))

        my_painting.circle(10)
        # we can also use turtle.dot

        my_painting.penup()
        my_painting.forward(60)
        my_painting.pendown()
        my_painting.end_fill()


x = -275
y = 300

for _ in range(10):
    y -= 50
    my_painting.goto(x, y)
    drawing()



my_screen.exitonclick()
