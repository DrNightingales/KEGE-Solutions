best = None
n = 1
# Справа всегда добавляются два бита, поэтому R >= 4*N.
while best is None or 4 * n < best:
    bits = bin(n)[2:]
    if n % 2 == 0:
        bits = "11" + bits + "11"
    else:
        bits = "1" + bits + "00"
    r = int(bits, 2)
    if r > 95 and (best is None or r < best):
        best = r
    n += 1
print(best)
