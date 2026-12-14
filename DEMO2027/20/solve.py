def moves(a, b):
    return [(a + 4, b), (a, b + 4), (2 * a, b), (a, 2 * b)]


def win1(a, b):
    # Из завершённой позиции ходить уже нельзя.
    if a + b >= 133:
        return False
    return any(x + y >= 133 for x, y in moves(a, b))


def lose1(a, b):
    # После любого нашего хода соперник выигрывает сразу.
    return a + b < 133 and all(win1(x, y) for x, y in moves(a, b))


def win2(a, b):
    return a + b < 133 and any(lose1(x, y) for x, y in moves(a, b))


answers = []
for s in range(1, 116):
    if not win1(17, s) and win2(17, s):
        answers.append(s)
print(*answers[:2])
