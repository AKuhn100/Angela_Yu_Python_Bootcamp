import turtle

class Score(turtle.Turtle):
    def __init__(self, state, data):
        super().__init__()
        self.state_data = data[data.state == f"{state}"]
        # Note to Self:
        # self.state_data.x is actually a 1 element series, and calling int
        # converts it to just the entry without the index
        # BUT, this functionality is depricated, so in the future
        # one will have to add .item() at the end to pull out the entry
        # without the index number
        self.x = int(self.state_data.x)
        self.y = int(self.state_data.y)
        self.score_point(state)

    def score_point(self, state):
        self.hideturtle()
        self.penup()
        self.color("black")
        self.teleport(self.x, self.y)
        self.write(arg=f"{state}")
