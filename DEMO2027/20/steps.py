def win1(a, b):
    if a + b >= 133:
        return False
    return (a + 4 + b >= 133 or a + b + 4 >= 133
            or 2 * a + b >= 133 or a + 2 * b >= 133)


def lose1(a, b):
    if a + b >= 133:
        return False
    # Как бы Ваня ни сходил, Петя сможет выиграть.
    return (win1(a + 4, b) and win1(a, b + 4)
            and win1(2 * a, b) and win1(a, 2 * b))


def win2(a, b):
    if a + b >= 133:
        return False
    return (lose1(a + 4, b) or lose1(a, b + 4)
            or lose1(2 * a, b) or lose1(a, 2 * b))


answers = []
for s in range(1, 116):
    if not win1(17, s) and win2(17, s):
        answers.append(s)
print(*answers[:2])
