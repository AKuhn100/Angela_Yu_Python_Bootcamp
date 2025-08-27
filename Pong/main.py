from turtle import Screen
from UI import UI
from ball import Ball
from paddle import Paddle
import time

#Initialize Turtle GUI
screen = Screen()
screen.setup(500,500)
screen.bgcolor("Black")
screen.tracer(0)
ui = UI()
def clear_game(ball, paddles):
    ball.hideturtle()
    for link in paddles.left_paddle:
        link.hideturtle()
    for link in paddles.right_paddle:
        link.hideturtle()


def play_pong():
    # Create UI, Ball, and Paddles
    ball = Ball()
    paddles = Paddle()

    # Enable Keybinds
    screen.listen()
    screen.onkey(None, "space")
    screen.onkey(paddles.move_left_paddle_up,"w")
    screen.onkey(paddles.move_left_paddle_down,"s")
    screen.onkey(paddles.move_right_paddle_up,"Up")
    screen.onkey(paddles.move_right_paddle_down,"Down")

    #Start Game
    game_on = True
    while game_on:
        time.sleep(0.001)
        screen.update()
        ball.move_ball()
        ball.point(ui)
        paddles.collide_with_paddle(ball)
        if not ball.game_on:
            game_on = False
            ui.create_scoreboards()
    clear_game(ball, paddles)
    screen.onkey(play_pong, "space")




play_pong()

screen.exitonclick()