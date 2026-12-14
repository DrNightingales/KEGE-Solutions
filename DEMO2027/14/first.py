for x in "0123456789ABCDEFGHIJKL":
    a = int("27" + x + "98876", 22)
    b = int("26" + x + "51", 22)
    c = int("711" + x + "5", 22)
    if (a + b + c) % 21 == 0:
        print((a + b + c) // 21)
        break
