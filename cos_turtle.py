import os
import sys
import math

# Указываем виртуальному окружению путь к графической библиотеке Tcl/Tk
base_python = sys.base_prefix
os.environ["TCL_LIBRARY"] = os.path.join(base_python, "tcl", "tcl8.6")
os.environ["TK_LIBRARY"] = os.path.join(base_python, "tcl", "tk8.6")

import turtle


def draw_cos_part(t):
    angle = 60
    hypotenuse = math.pow(15, 2)
    adjacent = hypotenuse * math.cos(math.radians(angle))

    t.color("blue")
    t.pensize(3)

    t.forward(adjacent)
    t.left(90)


if __name__ == "__main__":
    screen = turtle.Screen()
    screen.title("Проверка части с косинусом")
    t = turtle.Turtle()
    draw_cos_part(t)
    turtle.done()
