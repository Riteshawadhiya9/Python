import turtle as t
from colorsys import hsv_to_rgb

t.tracer(50)
t.bgcolor("black")
t.pensize(2)
h = 0
for i in range(350):
    h += 0.0021
    c = hsv_to_rgb(1, h, 1)
    t.color(c)
    t.goto(0, 0)
    t.circle(180 - i / 4, 90)
    t.circle(40)
    t.circle(180 - i / 4, -60)
    t.right(50)
t.done()