import sys


class LibraryError(Exception):
    pass


class NoTransferedFilterText(LibraryError):
    pass


class IncorrectText(LibraryError):
    pass


class IncorrectSort(LibraryError):
    pass


class NoArgumentError(LibraryError):
    pass


def run():
    if len(sys.argv) < 2:
        raise NoArgumentError("Вы не передали аргументов")
    action = sys.argv[1]

    books = {
        "Над кукушкиным гнездом": "Кизи",
        "Трудно быть богом": "Стругацкие",
        "Пикник на обочине": "Стругацкие",
        "Искусство любить": "Фромм",
        "Граф Монте-Кристо": "Дюма",
    }
    if action == "filter":
        if len(sys.argv) < 3:
            raise NoTransferedFilterText("Вы не написали автора для фильтрации")
        author = sys.argv[2]
        if author not in books.values():
            raise NoTransferedFilterText("Такого автора не существует")
        filtered = filter(lambda item: item[1] == author, books.items())
        result = list(map(lambda item: f"{item[0]} — {item[1]}", filtered))
        for line in result:
            print(line)

    elif action == "sort":
        if len(sys.argv) < 3:
            raise IncorrectSort("Вы не ввели условие сортировки")
        sort_by = sys.argv[2]
        lines = list(map(lambda item: f"{item[0]} — {item[1]}", books.items()))
        if sort_by == "author":
            lines.sort(key=lambda s: s.split(" — ")[1])
        elif sort_by == "book":
            lines.sort(key=lambda s: s.split(" — ")[0])
        else:
            raise IncorrectSort("Условие сортировки должно быть author или book")
        for line in lines:
            print(line)

    else:
        raise IncorrectText("Вы не ввели ни одну корректную команду")


def main():
    try:
        run()
    except LibraryError as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
