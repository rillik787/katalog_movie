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

    if choice == '4':
        start = int(input("Начало десятилетия (например, 1990): "))
        for m in movies:
            if start <= m['year'] <= start + 9:
                print(f"{m['year']} - {m['title']}")
    elif choice == '0':
        print("Выход...")
        break