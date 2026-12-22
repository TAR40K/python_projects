import sys


def main():
    if len(sys.argv) < 2:
        print("Вы не ввели аргументы для запуска программы")
        sys.exit(1)

    action = sys.argv[1]

    books = {
        "Над кукушкиным гнездом": "Кен Кизи",
        "Трудно быть богом": "Стругацкие",
        "Пикник на обочине": "Стругацкие",
        "Искусство любить": "Эрих Фромм",
        "Граф Монте-Кристо": "Александр Дюма",
    }

    if action == "filter":
        author = sys.argv[2]
        filtered = filter(lambda item: item[1] == author, books.items())
        result = list(map(lambda item: f"{item[0]} — {item[1]}", filtered))
        for line in result:
            print(line)

    elif action == "sort":
        sort_by = sys.argv[2]
        lines = list(map(lambda item: f"{item[0]} — {item[1]}", books.items()))
        if sort_by == "author":
            lines.sort(key=lambda s: s.split(" — ")[1])
        elif sort_by == "book":
            lines.sort(key=lambda s: s.split(" — ")[0])
        for line in lines:
            print(line)

    else:
        print(f"Неизвестный action: {action}")
        sys.exit(1)


if __name__ == "__main__":
    main()
