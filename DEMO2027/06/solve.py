import turtle as t

k = 8
t.setup(780, 740)
t.setworldcoordinates(-6*k, -6*k, 90*k, 85*k)
t.tracer(0)
t.left(90)
t.pensize(2)


def rectangle(a, b):
    # Запомним координаты вершин в единицах задачи.
    xs, ys = [], []
    for i in range(6):
        for length in (a, b):
            t.forward(length * k)
            t.right(90)
            xs.append(round(t.xcor() / k))
            ys.append(round(t.ycor() / k))
    return min(xs), max(xs), min(ys), max(ys)


x1, x2, y1, y2 = rectangle(24, 30)
t.penup()
t.forward(2 * k)
t.right(90)
t.forward(10 * k)
t.left(90)
t.pendown()
u1, u2, v1, v2 = rectangle(75, 71)

t.penup()
total = 0
for x in range(x1, x2 + 1):
    for y in range(y1, y2 + 1):
        if u1 <= x <= u2 and v1 <= y <= v2:
            t.goto(x * k, y * k)
            t.dot(4, "navy")
            total += 1
print(total)
t.hideturtle()
t.update()
t.done()
