from functools import cache


@cache
def f(n):
    if n == 1:
        return 1
    return n * f(n - 1)


# Считаем по порядку, чтобы f(n - 1) уже была в памяти.
for i in range(1, 3039):
    f(i)
print((f(3038) + 5 * f(3037)) // f(3036))
