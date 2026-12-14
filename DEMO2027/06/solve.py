from turtle import *

setup(800, 720)
tracer(0)
k = 8
penup()
goto(-320, -300)  # Здесь будет начало координат.
left(90)
pendown()

for i in range(6):
    forward(24 * k)
    right(90)
    forward(30 * k)
    right(90)

penup()
forward(2 * k)
right(90)
forward(10 * k)
left(90)
pendown()

for i in range(6):
    forward(75 * k)
    right(90)
    forward(71 * k)
    right(90)

# Покроем сеткой первый прямоугольник и его окрестность.
penup()
for x in range(-1, 33):
    for y in range(-1, 27):
        goto(-320 + x * k, -300 + y * k)
        dot(3, "navy")
hideturtle()
update()
done()
