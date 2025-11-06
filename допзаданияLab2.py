from csv import reader
import random
from collections import Counter
with open('books-en.csv') as csvfile:
    table = list(reader(csvfile, delimiter=';'))

# Допзадание 1: Перечень издательств без повторений
print("Допзадание 1. Перечень издательств без повторений:")
publishers = set()
for row in table[1:]:  # пропускаем заголовок
    publishers.add(row[4]) 

print(f"Всего уникальных издательств: {len(publishers)}")
print("Список издательств:")
for publisher in sorted(publishers):
    print(f"  - {publisher}")

# Допзадание 2: Самые популярные 20 книг
print("\nДопзадание 2. Самые популярные 20 книг:")

# Считаем популярность 
book_popularity = []
for row in table[1:]:
        # Пытаемся преобразовать в число
        popularity = float(row[5])  
        book_popularity.append((row[1], row[2], popularity))  # название, автор, популярность

# Сортируем по популярности (по убыванию) и берем топ-20
print("Топ-20 самых популярных книг:")
print('N___Name__________Author____________Populayty')
if book_popularity:
    top_books = sorted(book_popularity, key=lambda x: x[2], reverse=True)[:20]
    for i in range (1,21):
        print(i, top_books[i-1])