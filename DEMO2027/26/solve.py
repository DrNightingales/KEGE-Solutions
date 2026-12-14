totals = {}
copies = []
used = 0
with open("demo_26.txt") as file:
    n, capacity = map(int, file.readline().split())
    for line in file:
        time, client, size = line.split()
        client = int(client)
        size = int(size)
        totals[client] = totals.get(client, 0) + size

        if used + size > capacity:
            # Новый запрос попадёт уже в очищенный раздел.
            if time <= "11:59:59":
                copies.append(used)
            used = 0
        used += size

leader = max(totals, key=totals.get)
copies.sort(reverse=True)
print(leader, copies[0] + copies[1])
