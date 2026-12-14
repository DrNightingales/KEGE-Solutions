for x in range(2030, 0, -1):
    n = 7**170 + 7**100 - x
    zeros = 0
    while n > 0:
        if n % 7 == 0:
            zeros += 1
        n //= 7
    if zeros == 71:
        print(x)
        break
