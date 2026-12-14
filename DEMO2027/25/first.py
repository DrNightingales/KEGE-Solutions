from math import isqrt


def divisor(n):
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return d  # Первый делитель больше единицы прост.
    return n


n = 1103285717
found = 0
while found < 5:
    n += 1
    p = divisor(n)
    if p == n or str(p).count("16") != 1:
        continue
    q = n // p
    if str(q).count("16") == 1 and divisor(q) == q:
        print(n, p)
        found += 1
