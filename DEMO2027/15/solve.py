for a in range(90, 0, -1):
    ok = True
    for x in range(70, 91):
        # Внутри отрезка посылка импликации истинна.
        if not (x % a == 0 or x % 22 != 0):
            ok = False
            break
    if ok:
        print(a)
        break
