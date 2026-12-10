import os
import sys
# Импортируем только cos, pow и radians (sin запрещен / не импортируется)
from math import cos, pow, radians

base_python = sys.base_prefix
os.environ["TCL_LIBRARY"] = os.path.join(base_python, "tcl", "tcl8.6")
os.environ["TK_LIBRARY"] = os.path.join(base_python, "tcl", "tk8.6")

import turtle
import sin_part

# Запрещаем прямой вызов sin в этом файле
def sin(*args, **kwargs):
    raise RuntimeError("Использование sin запрещено! Бери значение из sin_part.")

angle_cos = 60
my_cos = cos(radians(angle_cos))
other_cos = my_cos  # Оставляем для совместимости, если напарник еще ссылается на это имя

def draw_triangle(my_cos, t):
    hypo = pow(15, 2)
    adj = hypo * my_cos
    opposite = hypo * sin_part.my_sin

    t.color("blue")
    t.pensize(3)

    # Строим прямоугольный треугольник от прилежащего катета
    t.forward(adj)
    t.left(120)          # Внутренний угол 60° (180 - 60 = 120)
    t.forward(hypo)
    t.setheading(-90)    # Поворот строго вниз для замыкания противолежащим катетом
    t.forward(opposite)

if __name__ == "__main__":
    # Вычисляем sin^2(60) через формулу 1 - cos^2(60), как у напарника
    other_sin_sqr = 1 - pow(my_cos, 2)
    print(f"sin^2(60) = {other_sin_sqr}\n"
          f"cos^2(60) = {pow(my_cos, 2)}")

    screen = turtle.Screen()
    screen.title("Треугольник (часть с косинусом)")
    chercher = turtle.Turtle()
    draw_triangle(my_cos, chercher)
    turtle.done()
