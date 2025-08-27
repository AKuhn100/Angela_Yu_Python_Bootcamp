from turtle import Turtle, Screen
from random import uniform as u
from random import randrange as i

# innitialize tim
tim = Turtle()
tim.shape("turtle")
tim.color("blue")
tim.speed(0)
tim.pensize(1)

#define color randomization function
def set_color():
    r = u(0, 1)
    g = u(0, 1)
    b = u(0, 1)
    tim.color(r, g, b)
#
# #define random turning and step forward function
# def random_walk():
#     turn_angle = i(0, 360, 90)
#     tim.right(turn_angle)
#     tim.forward(25)

# #define function to call other functions in a loop num_steps times
# def main(num_steps):
#     for side_number in range(0, num_steps):
#         set_color()
#         random_walk()

#call main function
# main(100)

def draw_circle(radius):
    tim.circle(radius)

def draw_spirograph(n):
    for _ in range(0, n):
        set_color()
        draw_circle(100)
        tim.right(360/n)

draw_spirograph(1000)













screen = Screen()
screen.exitonclick()