movies = []
current_id = 1

while True:
    print("\n--- ИТОГОВАЯ КАРТОТЕКА ФИЛЬМОВ ---")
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
        print("Фильм успешно добавлен!")

    elif user_input == '2':
        del_id = int(input("Введи ID для удаления: "))
        movies = [m for m in movies if m["id"] != del_id]
        print("Готово!")

    elif user_input == '3':
        print("\n--- СПИСОК ВСЕХ ФИЛЬМОВ ---")
        if not movies:
            print("Картотека пока пуста.")
        else:
            for m in movies:
                print(f"ID: {m['id']} | Название: {m['title']} | Год: {m['year']}")

    elif user_input == '4':
        start = int(input("Начало десятилетия (например, 1990): "))
        print(f"\n--- ФИЛЬМЫ {start}-{start + 9} ГОДОВ ---")
        found = False
        for m in movies:
            if start <= m['year'] <= start + 9:
                print(f"{m['year']} - {m['title']}")
                found = True
        if not found:
            print("В этом десятилетии фильмов не найдено.")

    elif user_input == '0':
        print("Программа завершена. До свидания!")
        break

    else:
        print("Ошибка! Введи цифру от 0 до 4.")