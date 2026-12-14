with open("demo_17.txt") as file:
    a = list(map(int, file))

m = min(a)
count = 0
best = 0
for i in range(len(a) - 1):
    x, y = a[i], a[i + 1]
    if x % 33 == m or y % 33 == m:
        count += 1
        best = max(best, x + y)
print(count, best)
