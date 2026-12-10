from turtle import *
from math import sin, cos, pow, radians

angle_sin = 60
my_sin = sin(radians(angle_sin))

def draw_part(my_sin, t):
    hypo = pow(15, 2)
    opposite = hypo * my_sin
    t.color("purple")
    t.forward(opposite)
    t.left(150)
    t.forward(hypo)

if __name__ == "__main__":
    formula = pow(my_sin, 2) + pow(cos(radians(angle_sin)), 2)
    print(formula)
