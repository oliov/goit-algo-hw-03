"""
Завдання 1

Напишіть програму на Python, яка рекурсивно копіює файли у вихідній директорії, переміщає їх до нової директорії та сортує в піддиректорії, назви яких базуються на розширенні файлів.


Також візьміть до уваги наступні умови:


1. Парсинг аргументів. Скрипт має приймати два аргументи командного рядка: шлях до вихідної директорії та шлях до директорії призначення (за замовчуванням, якщо тека призначення не була передана, вона повинна бути з назвою dist).


2. Рекурсивне читання директорій:

    Має бути написана функція, яка приймає шлях до директорії як аргумент.
    Функція має перебирати всі елементи у директорії.
    Якщо елемент є директорією, функція повинна викликати саму себе рекурсивно для цієї директорії.
    Якщо елемент є файлом, він має бути доступним для копіювання.


3. Копіювання файлів:

    Для кожного типу файлів має бути створений новий шлях у вихідній директорії, використовуючи розширення файлу для назви піддиректорії.
    Файл з відповідним типом має бути скопійований у відповідну піддиректорію.


4. Обробка винятків. Код має правильно обробляти винятки, наприклад, помилки доступу до файлів або директорій.
"""


from pathlib import Path
import shutil
import sys


def read_dir(src, dst='dist'):
    try:
        base_path = Path(src)
        for object_ in base_path.iterdir():
            if object_.is_dir():
                read_dir(object_, dst)
            if object_.is_file():
                copy_file(object_, dst)
            print(object_)
    except Exception as err_msg:
        print(err_msg)

def copy_file(src, dst):
    try:
        dst_dir = Path(dst + '/' + src.suffix.replace('.', ''))
        dst_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy(str(src), str(dst_dir)) 
    except Exception as err_msg:
        print(err_msg)


def main():
    if len(sys.argv) < 2:
        print("pass src dir")
        return -1
    elif len(sys.argv) == 3:
        read_dir(sys.argv[1], sys.argv[2])
        return 0
    elif len(sys.argv) == 2:
        read_dir(sys.argv[1])
        return 0


if __name__ == "__main__":
    main()