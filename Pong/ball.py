from turtle import Turtle
import random
BALL_SPEED = 2
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.initial_heading = random.randint(-60,60)
        self.create_ball()
        self.game_on = True
    def create_ball(self):
        self.color("white")
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.setheading(self.initial_heading)
        self.penup()
    def move_ball(self):
        self.forward(BALL_SPEED)
        y_coord = self.ycor()
        heading = self.heading()
        if y_coord > 450 or y_coord < -450:
            self.setheading(-heading)
    def point(self, ui):
        x_coord = self.xcor()
        if x_coord > 750:
            self.game_on = False
            ui.score_left += 1
        elif x_coord < -750:
            self.game_on = False
            ui.score_right += 1



