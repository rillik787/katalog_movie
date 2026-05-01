movies = []
current_id = 1

while True:
    print("\n--- СУПЕР КАРТОТЕКА ФИЛЬМОВ ---")
    print("1. Добавить фильм")
    print("2. Удалить фильм")
    print("3. Показать все")
    print("4. Топ по десятилетию")
    print("0. Выход")

    choice = input("ЧТО ДЕЛАЕМ?: ")

    if choice == '1':
        title = input("Название: ")
        year = int(input("Год: "))
        movies.append({"id": current_id, "title": title, "year": year})
        current_id += 1
        print("Добавлено!")
    elif choice == '2':
        del_id = int(input("Введи ID для удаления: "))
        movies = [m for m in movies if m["id"] != del_id]
        print("Удалено!")
    elif choice == '3':
        for m in movies:
            print(f"ID:{m['id']} | Название: {m['title']} | Год:{m['year']}")
    elif choice == '4':
        start = int(input("Начало десятилетия (например, 1990): "))
        for m in movies:
            if start <= m['year'] <= start + 9:
                print(f"{m['year']} - {m['title']}")
    elif choice == '0':
        print("Всего доброго! Завершаем работу...")
        break
    else:
        print("Ошибка! Введи цифру от 0 до 4.")