from csv import reader  # подкючили библиотеку
import random

with open('books-en.csv') as csvfile:
    table =list( reader(csvfile, delimiter=';')) #разделитель

#1
    count_30=0
    for row in table:
        if len(row[1])>30:
            count_30+=1
    print('Задание 1. количество записей, у которых в поле Название строка длиннее 30 символов:', count_30)

#2
    search = input('Search for: ')
    for row in table[1:]:
        if (row[2].find(search) != -1):
            print(row)




#3
    f = open('result.txt','w')  # открытие в режиме записи
    k=1
    for i in range(20):
        k+=1
        rand = random.randint(1,9410)
        row = table[rand]
        line = f"{rand} {row[2]}. \"{row[1]}\" - {row[3]}\n"  # добавлен \n
        f.write(line)
    f.close()
        


#4
    import xml.etree.ElementTree as ET

    # Парсинг XML
    tree = ET.parse('currency.xml')
    root = tree.getroot()

    # Создаем списки
    char_codes = []
    values = []

    # Извлекаем данные из каждого элемента Valute
    for valute in root.findall('Valute'):
        char_code = valute.find('CharCode').text
        value = valute.find('Value').text

        # Приведение типов: Value в float, CharCode остается строкой
        char_codes.append(char_code)
        values.append(float(value.replace(',', '.')))

    # Вывод результатов
    print("Задание 4.")
    print("CharCodes:", char_codes)
    print("Values:", values)

