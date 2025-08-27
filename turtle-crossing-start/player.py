from turtle import Turtle
STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280

class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.create_player()

    def create_player(self):
        self.color("white")
        self.shape("turtle")
        self.setheading(90)
        self.penup()
        self.teleport(0, -250)

    def up(self):
        self.setheading(90)
        self.forward(MOVE_DISTANCE)

    def down(self):
        self.setheading(270)
        self.forward(MOVE_DISTANCE)

    def right(self):
        self.setheading(0)
        self.forward(MOVE_DISTANCE)

    def left(self):
        self.setheading(180)
        self.forward(MOVE_DISTANCE)

    def reach_finish(self):
            self.teleport(0,-250)
            self.setheading(90)



