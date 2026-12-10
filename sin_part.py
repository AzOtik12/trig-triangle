from turtle import *
from math import sin, pow, radians

angle_sin = 60
my_sin = sin(radians(angle_sin))
# formula = pow(my_sin, 2) + (1 - pow(my_sin, 2))

def draw_part(my_sin):
    chercher = Turtle()
    hypo = pow(15, 2)
    opposite = hypo * my_sin

    chercher.forward(opposite)
    chercher.left(150)
    chercher.forward(hypo)

# print(formula)
