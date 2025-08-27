from turtle import Turtle

class UI(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.draw_net()
        self.score_left = 0
        self.score_right = 0
        self.left_score = Turtle()
        self.right_score = Turtle()
        self.create_scoreboards()
    def draw_net(self):
        line = Turtle()
        line.speed(speed="fastest")
        line.color("white")
        line.width(10)
        line.teleport(0,-500)
        line.setheading(90)
        for _ in range(10):
            line.forward(50)
            line.penup()
            line.forward(50)
            line.pendown()

    def create_scoreboards(self):
        self.left_score.clear()
        self.left_score.color("white")
        self.left_score.teleport(-80, 400)
        self.left_score.hideturtle()
        self.left_score.write(f"{self.score_left}", font=(f"Arial", 50, "normal"))
        self.right_score.clear()
        self.right_score.color("white")
        self.right_score.teleport(50, 400)
        self.right_score.hideturtle()
        self.right_score.write(f"{self.score_right}", font=(f"Arial", 50, "normal"))


