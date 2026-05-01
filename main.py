movies = []
current_id = 1

while True:
    print("\n--- СУПЕР КАРТОТЕКА ФИЛЬМОВ ---")
    print("1. Добавить фильм")
    print("2. Удалить фильм")
    print("3. Показать все")
    print("4. Топ по десятилетию")
    print("0. Выход")

    choice = input("ВВОД ДЕЙСТВИЯ: ")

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
    elif choice == '0':
        print("Всего доброго! Завершаем работу...")
        break
    else:
        print("Ошибка! Введи цифру от 0 до 4.")