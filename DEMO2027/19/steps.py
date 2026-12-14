def win1(a, b):
    if a + b >= 133:
        return False
    return (a + 4 + b >= 133 or a + b + 4 >= 133
            or 2 * a + b >= 133 or a + 2 * b >= 133)


for s in range(1, 116):
    # Достаточно одного неудачного хода Пети.
    if (win1(21, s) or win1(17, s + 4)
            or win1(34, s) or win1(17, 2 * s)):
        print(s)
        break
