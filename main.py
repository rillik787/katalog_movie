movies = []
current_id = 1

while True:
    print("\n--- СУПЕР КАРТОТЕКА ФИЛЬМОВ ---")
    print("1. Добавить фильм")
    print("2. Удалить фильм")
    print("3. Показать все")
    print("4. Топ по десятилетию")
    print("0. Выход")
    choice = input("Выбери действие: ")

    if choice == '0':
        break
