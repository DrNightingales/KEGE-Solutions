from itertools import permutations, product

# Прочерк означает, что значение неизвестно.
part = ["-010", "0--0", "-11-"]
rows = []
for w, x, y, z in product(range(2), repeat=4):
    a = x == (not y)
    b = not (w <= x)
    if not ((a <= b) or not z):
        rows.append((w, x, y, z))

for order in permutations(range(4)):
    # Выберем три разные строки и зададим их порядок.
    for sample in permutations(rows, 3):
        ok = True
        for i in range(3):
            for j in range(4):
                digit = part[i][j]
                value = sample[i][order[j]]
                if digit != "-" and int(digit) != value:
                    ok = False
        if ok:
            print("".join("wxyz"[k] for k in order))
            break
