from turtle import Turtle, Screen

class Snake:
    def __init__(self):
        self.starting_positions = [(0,0), (-20, 0), (-40,0)]
        self.segments = []
        self.screen = Screen()
        self.create_snake()
        self.move_segments()
        self.head = self.segments[0]
        self.hit_body = False

    def create_snake(self):
        for position in self.starting_positions:
            new_segment = Turtle(shape="square")
            new_segment.color("white")
            new_segment.penup()
            new_segment.goto(position)
            self.segments.append(new_segment)

    def move_segments(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            end_position = self.segments[seg_num - 1].position()
            self.segments[seg_num].goto(end_position)
        self.segments[0].forward(20)

    def up(self):
        heading = self.segments[0].heading()
        if heading == 0 or heading == 180:
            self.segments[0].setheading(90)

    def down(self):
        heading = self.segments[0].heading()
        if heading == 0 or heading == 180:
            self.segments[0].setheading(270)

    def right(self):
        heading = self.segments[0].heading()
        if heading == 90 or heading == 270:
            self.segments[0].setheading(0)

    def left(self):
        heading = self.segments[0].heading()
        if heading == 90 or heading == 270:
            self.segments[0].setheading(180)

    def elongate(self):
        last_segment = self.segments[-1]
        heading_last_segment = last_segment.heading()
        x_last_segment = last_segment.xcor()
        y_last_segment = last_segment.ycor()
        new_segment = Turtle(shape="square")
        new_segment.color("white")
        new_segment.penup()
        if heading_last_segment == 0:
            new_segment.goto(x_last_segment - 20, y_last_segment)
        elif heading_last_segment == 90:
            new_segment.goto(x_last_segment, y_last_segment - 20)
        elif heading_last_segment == 180:
            new_segment.goto(x_last_segment + 20, y_last_segment)
        else:
            new_segment.goto(x_last_segment, y_last_segment + 20)
        self.segments.append(new_segment)

    def hit_tail(self):
        for segment in self.segments[1:len(self.segments)-1]:
            if segment.distance(self.head) <=10:
                self.hit_body = True

    def reset(self):
        for segment in self.segments:
            segment.goto(1000,1000)
        self.segments.clear()
        self.create_snake()
        self.move_segments()
        self.head = self.segments[0]
        self.hit_body = False






