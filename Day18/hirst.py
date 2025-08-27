import colorgram
import random
import turtle as t

t.colormode(255)
tim = t.Turtle()
tim.penup()
tim.speed(0)



def get_colors(path, num_colors):
    colors = colorgram.extract(path, num_colors)
    rgbs = []
    for _ in range(num_colors):
        color = colors[_]
        rgb = color.rgb
        red = rgb.r
        green = rgb.g
        blue = rgb.b
        final = (red, green, blue)
        rgbs.append(final)
    return rgbs

def draw_dots(palette):
    tim.teleport(-300, -300)
    for i in range(40):
        for j in range(40):
            u = random.choice(palette)
            tim.dot(10, u)
            tim.forward(15)
        y = tim.ycor() + 15
        tim.teleport(-300, y)



def main():
    rgbs = get_colors('image.jpg', 10)
    draw_dots(rgbs)
    screen = t.Screen()
    screen.exitonclick()

main()
