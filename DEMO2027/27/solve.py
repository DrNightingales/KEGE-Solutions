from math import dist

particles = []
with open("demo_27.txt") as file:
    for line in file:
        fields = line.replace(",", ".").split()
        x, y, vx, vy, m = map(float, fields[:5])
        energy = m * (vx**2 + vy**2) / 2
        particles.append((energy, x, y, fields[5]))

# Энергия стоит первой, поэтому сортируем по ней.
particles.sort()
groups = []
for p in particles:
    if not groups or p[0] - lowest > 2:
        lowest = p[0]  # Сравниваем с минимумом всей группы.
        groups.append([])
    groups[-1].append(p)

q1 = 0
q2 = 0
for group in groups:
    # Частицы уже идут по возрастанию энергии.
    center = group[len(group) // 2]
    q2 = max(q2, center[0])

    points = []
    for energy, x, y, kind in group:
        if kind == "II":
            for point in points:
                q1 = max(q1, dist(point, (x, y)))
            points.append((x, y))

print(int(q1 * 10000), int(q2 * 10000))
