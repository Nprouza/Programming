import turtle
import colorsys

t = turtle.Turtle()
s = turtle.Screen()
s.bgcolor("black")
t.speed(5)
turtle.tracer(4, 10)
h = 0.0
n = 120
for i in range(250):
    c = colorsys.hsv_to_rgb(h, 0.95, 1)
    h += 1 / n
    t.color(c)
    t.circle(i * 1.2)
    t.left(61)
    t.forward(i * 0.2)
    t.width(i/150 + 1)

turtle.done()

