def main():
    books = {
        "Над кукушкиным гнездом": "Кен Кизи",
        "Трудно быть богом": "Стругацкие",
        "Пикник на обочине": "Стругацкие",
        "Искусство любить": "Эрих Фромм",
        "Граф Монте-Кристо": "Александр Дюма",
    }
    for book, author in books.items():
        print(f"{author} - {book}\n")
    for author in set(books.values()):
        print(f"\n{author}")


if __name__ == "__main__":
    main()
