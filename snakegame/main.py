from turtle import Screen
from scoreboard import Scoreboard
from snake import Snake
from food import Food
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()
scoreboard

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move_segments()

    #Detect Collision with Food
    if snake.head.distance(food) < 15:
        print("nom nom nom")
        food.eaten()
        snake.elongate()
        scoreboard.ate_food()

    #Detect Collision with Wall
    head_x = snake.head.xcor()
    head_y = snake.head.ycor()
    if head_x >= 300 or head_x <= -300 or head_y >= 300 or head_y <= -300:
        scoreboard.reset()
        snake.reset()
    if snake.hit_body == True:
        scoreboard.reset()
        snake.reset()







screen.exitonclick()