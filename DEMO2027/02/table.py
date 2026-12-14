print("w x y z")
for w in range(2):
    for x in range(2):
        for y in range(2):
            for z in range(2):
                a = x == (not y)
                b = not (w <= x)
                if not ((a <= b) or not z):
                    print(w, x, y, z)
