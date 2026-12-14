def moves(a, b):
    return [(a + 4, b), (a, b + 4), (2 * a, b), (a, 2 * b)]


def win1(a, b):
    # Из завершённой позиции ходить уже нельзя.
    if a + b >= 133:
        return False
    return any(x + y >= 133 for x, y in moves(a, b))


for s in range(1, 116):
    if any(win1(x, y) for x, y in moves(17, s)):
        print(s)
        break
