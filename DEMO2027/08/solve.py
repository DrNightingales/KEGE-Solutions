from itertools import product

number = 0
for word in product("АЕКНТЦ", repeat=5):
    number += 1
    if number % 2 == 0 and word[0] not in "АЕК" and "Т" in word:
        print(number)
        break
