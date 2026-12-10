import math
import turtle

def draw_cos_part(t):
    angle = 60
    # Задаем длину гипотенузы через math.pow (15 в квадрате = 225 пикселей)
    hypotenuse = math.pow(15, 2)
    
    # Прилежащий катет рассчитываем через косинус: c * cos(60°)
    adjacent = hypotenuse * math.cos(math.radians(angle))

    t.color("blue")
    t.pensize(3)

    # 1. Рисуем нижний катет
    t.forward(adjacent)
    # 2. Делаем прямой угол (90 градусов) для напарника
    t.left(90)
