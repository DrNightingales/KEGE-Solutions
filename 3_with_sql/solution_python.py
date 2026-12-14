import csv

# По ID магазина находим его район.
districts = {}
# newline="" оставляет обработку переносов строк модулю csv.
with open("bVR9fwPYs-3.csv", encoding="utf-8", newline="") as file:
    rows = csv.reader(file)
    next(rows)  # Пропускаем заголовок.
    # Раскладываем строку по переменным. В _ кладём ненужный нам адрес.
    for shop_id, district, _ in rows:
        districts[shop_id] = district

# Эти артикулы заранее нашли на листе «Товар» через Ctrl+F.
# csv.reader читает артикулы как строки, поэтому в списке нужны кавычки.
articles = ["41", "42", "43", "50"]
prices = {}
with open("bVR9fwPYs-2.csv", encoding="utf-8", newline="") as file:
    rows = csv.reader(file)
    next(rows)
    for article, _, _, _, _, price in rows:
        if article in articles:
            prices[article] = int(price)

revenue = 0
with open("bVR9fwPYs-1.csv", encoding="utf-8", newline="") as file:
    rows = csv.reader(file)
    next(rows)
    for _, date, shop_id, article, packs, operation in rows:
        if operation != "Продажа" or districts[shop_id] != "Западный":
            continue  # Переходим к следующей операции.
        if article not in prices:  # Проверяем наличие ключа в словаре.
            continue

        # Все даты за один месяц. Положение дня зависит от настроек Calc.
        if "." in date:
            day = int(date.split(".")[0])  # 14.09.2025
        else:
            day = int(date.split("/")[1])  # 09/14/2025
        if 14 <= day <= 29:
            revenue += int(packs) * prices[article]

print(revenue)
