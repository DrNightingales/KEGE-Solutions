with open("demo_24.txt") as file:
    s = file.read().strip()

start = 0
best = 0
for i in range(len(s)):
    if s[i] in "-*":
        if i == 0 or s[i - 1] in "-*":
            start = i + 1  # После лишнего знака начнём заново.
    else:
        # Ноль в начале числа не может иметь продолжения.
        if i > 0 and s[i - 1] == "0":
            if i - 1 == start or s[i - 2] in "-*":
                start = i
        # Выражение должно заканчиваться цифрой.
        best = max(best, i - start + 1)
print(best)
