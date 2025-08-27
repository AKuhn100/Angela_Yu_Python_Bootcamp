import random
from turtle import Turtle
from scoreboard import Scoreboard
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.cars = []
        self.game_on = True

    def spawn_car(self):
        random_number = random.randint(0, 100)
        if random_number % 7 == 0:
            start_y = random.randint(-200,200)
            new_car = Turtle()
            new_car.shape('square')
            new_car.penup()
            new_car.color(random.choice(COLORS))
            new_car.shapesize(stretch_len=(random.randint(1, 3)))
            new_car.teleport(350, start_y)
            new_car.setheading(180)
            self.cars.append(new_car)

    def move_cars(self, score):
        for car in self.cars:
            car.forward(STARTING_MOVE_DISTANCE + score*MOVE_INCREMENT)

    def despawn_car(self):
        for car in self.cars:
            if car.xcor() < -300:
                car.hideturtle()
                self.cars.remove(car)

    def detect_collision(self, player):
        for car in self.cars:
            if car.distance(player) <= 20:
                self.game_on = False
                return self.game_on



