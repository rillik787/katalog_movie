movies = []
current_id = 1

while True:
    print("\n--- КАРТОТЕКА ФИЛЬМОВ ---")
    print("1. Добавить фильм")
    print("2. Удалить фильм")
    print("3. Показать все")
    print("4. Топ по десятилетию")
    print("0. Выход")

    choice = input("Выбери действие: ")

    if choice == '2':
        del_id = int(input("Введи ID для удаления: "))
        movies = [m for m in movies if m["id"] != del_id]
        print("Удалено!")
    elif choice == '0':
        print("Выход...")
        break