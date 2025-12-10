import turtle

my_practice = turtle.Turtle()
my_screen = turtle.Screen()


# events in python are just objects that can be triggered
def move_forward():
    my_practice.forward(10)


def turn_right():
    my_practice.right(45)


# to listen for an event
my_screen.listen()
# in order for it to listen, we have to bind a function that is triggered when a particular
# key is pressed on the keyboard. For example, on_key. We would be binding a function as seen above
my_screen.onkey(key='space', fun=move_forward)
my_screen.onkey(key='a', fun=turn_right)
# above fun = move_forward. We didnt add the function closing tags because it doesn't require it.
my_screen.exitonclick()
