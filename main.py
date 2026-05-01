movies = []
current_id = 1

while True:
    print("\n--- СУПЕР КАРТОТЕКА ФИЛЬМОВ ---")
    print("1. Добавить фильм")
    print("2. Удалить фильм")
    print("3. Показать все")
    print("4. Топ по десятилетию")
    print("0. Выход")

    user_input = input("Ваш выбор (0-4): ")

    if user_input == '1':
        title = input("Название: ")
        year = int(input("Год: "))
        movies.append({"id": current_id, "title": title, "year": year})
        current_id += 1
        print("Добавлено!")
    elif user_input == '2':
        del_id = int(input("Введи ID для удаления: "))
        movies = [m for m in movies if m["id"] != del_id]
        print("Удалено!")
    elif user_input == '3':
        for m in movies:
            print(f"ID:{m['id']} | Название: {m['title']} | Год:{m['year']}")
    elif user_input == '4':
        start = int(input("Начало десятилетия (например, 1990): "))
        for m in movies:
            if start <= m['year'] <= start + 9:
                print(f"{m['year']} - {m['title']}")
    elif user_input == '0':
        print("Программа завершена. До свидания!")
        break
    else:
        print("О нет! Нужно ввести цифру от 0 до 4!")