from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.goto(0, 280)
        self.color("white")
        self.data = open("data.txt")
        self.highscore = int(self.data.read())
        self.write(f"Current Score: {self.score}, High Score: {self.highscore}", align="center",
                   font=('Arial', 15, 'normal'))

    def update_scoreboard(self):
        self.clear()
        self.write(f"Current Score: {self.score}, High Score: {self.highscore}", align="center", font=('Arial', 15, 'normal'))

    def ate_food(self):
        self.score += 1
        self.update_scoreboard()
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(f"Game Over", align="center", font=('Arial', 100, 'normal'))

    def reset(self):
        if self.score > self.highscore:
            with open('data.txt', "w") as file:
                file.write((f"{self.score}"))
            self.data = open("data.txt")
            self.highscore = int(self.data.read())
        self.score = 0
        self.update_scoreboard()
