import csv
import sqlite3

# База существует в оперативной памяти, пока открыто соединение.
db = sqlite3.connect(":memory:")

# Столбцы каждой таблицы идут в том же порядке, что и в её CSV.
db.executescript("""
    CREATE TABLE движение (
        id_операции INTEGER PRIMARY KEY,
        дата TEXT,
        id_магазина TEXT,
        артикул INTEGER,
        упаковки INTEGER,
        операция TEXT
    );
    CREATE TABLE товары (
        артикул INTEGER PRIMARY KEY,
        отдел TEXT,
        название TEXT,
        единица TEXT,
        количество_в_упаковке INTEGER,
        цена INTEGER
    );
    CREATE TABLE магазины (
        id_магазина TEXT PRIMARY KEY,
        район TEXT,
        адрес TEXT
    );
""")


def load_csv(filename, insert_sql):
    # newline="" оставляет обработку переносов строк модулю csv.
    with open(filename, encoding="utf-8", newline="") as file:
        rows = csv.reader(file)
        next(rows)  # Пропускаем заголовок.
        # Для каждой строки SQLite подставляет значения на места знаков ?.
        db.executemany(insert_sql, rows)


load_csv("bVR9fwPYs-1.csv", "INSERT INTO движение VALUES (?, ?, ?, ?, ?, ?)")
load_csv("bVR9fwPYs-2.csv", "INSERT INTO товары VALUES (?, ?, ?, ?, ?, ?)")
load_csv("bVR9fwPYs-3.csv", "INSERT INTO магазины VALUES (?, ?, ?)")

# IN проверяет, есть ли артикул в списке. Артикулы нашли через Ctrl+F на листе «Товар».
# Все даты за один месяц. CASE выбирает, откуда взять две цифры дня.
# substr считает позиции с 1. В 14.09.2025 день начинается с 1, в 09/14/2025 с 4.
query = """
    SELECT SUM(упаковки * цена)
    FROM движение
    JOIN товары ON движение.артикул = товары.артикул
    JOIN магазины ON движение.id_магазина = магазины.id_магазина
    WHERE операция = 'Продажа'
      AND район = 'Западный'
      AND движение.артикул IN (41, 42, 43, 50)
      AND CASE
              WHEN дата LIKE '%.%' THEN substr(дата, 1, 2)
              ELSE substr(дата, 4, 2)
          END BETWEEN '14' AND '29'
"""

row = db.execute(query).fetchone()  # Получаем одну строку результата.
print(row[0])  # Сумма находится в первом столбце.
db.close()
