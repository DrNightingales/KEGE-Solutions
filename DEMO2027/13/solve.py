ip = [95, 106, 135, 150]
mask = [255, 255, 255, 0]
total = 0
for i in range(4):
    total += ip[i] & mask[i]  # Побитовое И для одного октета.
print(total)
