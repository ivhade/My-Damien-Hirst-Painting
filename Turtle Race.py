import turtle
import random

car_race = turtle.Turtle()
car_race.shape('turtle')
# just to define it before using it below
is_race_on = False
my_screen = turtle.Screen()
my_screen.bgcolor('black')
my_screen.setup(width=500, height=400)
# to input and get a variable in turtle.
user_bet = my_screen.textinput(title='let"s make a bet', prompt='who do you think would win the race?')
colours = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
speed = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
car_race.penup()

x = -200
y = -150

competitors = []

# This was needed to set the position
# Angela yu's code: bear in mind that the names of the variables are hers too
# create a list called all_turtles
# y_positions = [-70,-40, -10, 20, 50, 80]
# car_race.goto(x, y)
# I just wrote this formula to clone car_race to the number of colours available
# using range is easier
# eg for turtle_index in range (0,6):
# tim = Turtle(shape = 'turtle')
# tim.penup()
# tim.color(colour[turtle_index])
# tim.goto(x = 230, y = y_positions[turtle_index])
car_race.goto(x, y)
competitors.append(car_race)
car_race.color('red')
colours.remove('red')

for colour in colours:
    y += 50
    car_race2 = car_race.clone()
    car_race2.color(colour)
    car_race2.setpos(x, y)
    competitors.append(car_race2)

#  To prevent the while loop from starting prematurely
if user_bet:
    is_race_on = True

while is_race_on:
    for turtles in competitors:
        turtles.forward(random.choice(speed))
        if turtles.xcor() > 230:
            is_race_on = False
            winning_colour = turtles.pencolor()
            if winning_colour == user_bet:
                print('You"ve Won')
            else:
                print(f'You Lose, turtle"s colour is {winning_colour}')



    # the end of the screen is 250. thats for x


    # car_race2.forward(random.choice(speed))

my_screen.exitonclick()
