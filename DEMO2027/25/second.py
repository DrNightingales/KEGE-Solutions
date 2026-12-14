from itertools import product

digits = "0123456789"
# В маске восемь обязательных цифр. При 11 цифрах
# подошло бы по размеру только 10**10, но оно начинается с 1.
for length in range(3):
    for a, b in product(digits, repeat=2):
        for tail in product(digits, repeat=length):
            s = "3" + a + "12" + b + "14" + "".join(tail) + "5"
            n = int(s)
            if n % 1917 == 0:
                print(n, n // 1917)
