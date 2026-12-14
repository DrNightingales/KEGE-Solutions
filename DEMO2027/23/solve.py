from functools import cache


@cache
def ways(n):
    if n == 141:
        return 1  # Уже дошли, продолжать не нужно.
    if n > 141:
        return 0
    count = ways(n + 1)
    tens = n // 10 % 10
    units = n % 10
    if tens < units:
        swapped = n // 100 * 100 + units * 10 + tens
        count += ways(swapped)
    return count


print(ways(100))
