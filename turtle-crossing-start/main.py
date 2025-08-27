import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

#Initialize screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.tracer(0)

#Call Classes
player = Player()
cars = CarManager()
scoreboard = Scoreboard()
#Lister for Key Presses
screen.listen()
screen.onkey(player.up, "Up")
screen.onkey(player.down, "Down")
screen.onkey(player.left, "Left")
screen.onkey(player.right, "Right")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    cars.spawn_car()
    cars.move_cars(scoreboard.score)
    cars.despawn_car()
    cars.detect_collision(player)
    if player.ycor() > 280:
        player.reach_finish()
        scoreboard.reached_finish()
    elif cars.game_on == False:
        scoreboard.game_over()
        game_is_on = False

screen.exitonclick()

