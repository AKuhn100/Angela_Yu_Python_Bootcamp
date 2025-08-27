import turtle as t
import random

screen = t.Screen()
screen.setup(width=500, height= 400)
user_bet = t.textinput("Turtle Bet", "Pick a color of the rainbow:")
user_bet = user_bet.lower()
print(user_bet)
colors = ["red", "orange", "yellow", "green", "blue", "violet"]
y_positions = [-100, -66, -33, 33, 66, 100]
turtles = {}

def create_turtles():
    for _ in range(6):
        color_name = colors[_]
        turt = t.Turtle(shape="turtle")
        turt.color(color_name)
        turt.penup()
        turt.goto(-230, y_positions[_])
        turtles[color_name] = turt

def turtle_race():
    for _ in range(6):
        color_name = colors[_]
        dist = random.randint(0,10)
        turtle = turtles[color_name]
        turtle.forward(dist)

def finish_race():
    for _ in range(6):
        color_name = colors[_]
        turtle = turtles[color_name]
        x = turtle.xcor()
        if x >= 230:
             global race_on
             race_on = False
             winner = color_name
             return winner

def evaluate_bet(winner):
    if user_bet == winner:
        print("Your bet was correct!")
    else:
        print("Your bet was wrong.")


def main():
    create_turtles()
    global race_on
    race_on = True
    while race_on == True:
        turtle_race()
        finish_race()
    winner = finish_race()
    print(f"{winner} won the race!")
    evaluate_bet(winner)



main()
screen.exitonclick()