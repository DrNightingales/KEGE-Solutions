count = 0
with open("demo_9.csv", encoding="utf-8-sig") as file:
    for line in file:
        a = list(map(int, line.split(";")))
        if len(set(a)) == 5:
            ends = min(a) + max(a)
            if 2 * ends > sum(a) - ends:
                count += 1
print(count)
