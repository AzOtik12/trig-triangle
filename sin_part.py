from turtle import *
from math import sin, pow, radians

angle_sin = 60
my_sin = sin(radians(angle_sin))

def draw_triangle(my_sin, t):
    # Импортируем cos_turtle внутри функции, чтобы разорвать цикл импортов
    import cos_turtle
    
    hypo = pow(15, 2)
    opposite = hypo * my_sin
    adj = hypo * cos_turtle.other_cos
    
    t.color("purple")
    t.forward(opposite)
    t.left(150)
    t.forward(hypo)
    t.setheading(-90)
    t.forward(adj)

if __name__ == "__main__":
    other_cos_sqr = 1 - pow(my_sin, 2)
    print(f"cos^2(60) = {other_cos_sqr}\n"
          f"sin^2(60) = {pow(my_sin, 2)}")
    
    chercher = Turtle()
    draw_triangle(my_sin, chercher)
    done()

