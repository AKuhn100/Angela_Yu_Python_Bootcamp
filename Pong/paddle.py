from turtle import Turtle
import random
PADDLE_SPEED = 20
class Paddle:
    def __init__(self):
        self.positions = [-700, 700]
        self.left_paddle = []
        self.right_paddle = []
        self.create_paddle()

    def create_paddle(self):
        for position in self.positions:
            for _ in range(3):
                new_link = Turtle()
                new_link.penup()
                new_link.shape("square")
                new_link.color("white")
                y_coord = new_link.ycor()
                changed_y_coord = y_coord - (_*20)
                new_link.goto(position, changed_y_coord)
                if position == -700:
                    self.left_paddle.append(new_link)
                elif position == 700:
                    self.right_paddle.append(new_link)
        print(self.right_paddle)
        print(self.left_paddle)
    def move_left_paddle_up(self):
        for link in self.left_paddle:
            link.setheading(90)
            link.forward(PADDLE_SPEED)
    def move_left_paddle_down(self):
        for link in self.left_paddle:
            link.setheading(270)
            link.forward(PADDLE_SPEED)
    def move_right_paddle_up(self):
        for link in self.right_paddle:
            link.setheading(90)
            link.forward(PADDLE_SPEED)
    def move_right_paddle_down(self):
        for link in self.right_paddle:
            link.setheading(270)
            link.forward(PADDLE_SPEED)
    def collide_with_paddle(self, ball):
        heading = ball.heading()
        for link in self.left_paddle:
            if ball.distance(link) < 15:
                ball.setheading(random.randint(-60, 60))
                ball.forward(5)
        for link in self.right_paddle:
            if ball.distance(link) < 15:
                ball.setheading(random.randint(120, 240))
                ball.forward(5)



