seconds = 2 * 60 + 27
bits = 32000 * 16 * 2 * seconds
# Округлим вверх до целого Кбайт.
unit = 8 * 1024
print((bits + unit - 1) // unit)
