MENU_TEXT = (
    "1 - Добавить расход\n"
    "2 - Показать все расходы\n"
    "3 - Показать сумму расходов\n"
    "4 - Показать средний расход\n"
    "5 - Удалить расход по номеру\n"
    "6 - Напечатать красивый отчет\n"
    "7 - Выход\n> "
)
EXPENSES_LIST = []


def add_expense(expenses: list[float]):
    try:
        value = float(input("Введите расход: "))
    except ValueError:
        print("Нужно ввести число")
    else:
        expenses.append(value)


def show_all_expenses(expenses: list[float]):
    if not expenses:
        print("Расходов нет")
    for i, expense in enumerate(expenses):
        print(f"Расход номер {i + 1} на сумму {expense:.2f}")


def get_total(expenses: list[float]):
    return sum(expenses)


def get_average(expenses: list[float]):
    if not expenses:
        return "Расходов нет"
    average = sum(expenses) / len(expenses)
    return f"{average:.2f}"


def delete_expense(expenses: list[float]):
    try:
        num = int(input("Под каким номером удалить расход? "))
    except ValueError:
        print("Введите номер расхода")
        return
    if 1 <= num <= len(expenses):
        del expenses[num - 1]
    else:
        print("С таким номером расходов нет")


def print_report(expenses: list[float]):
    print("*" * 30)
    print("ОТЧЕТ ПО РАСХОДАМ".center(30))
    print("*" * 30)
    print("Список расходов:".center(30))
    show_all_expenses(expenses)
    print("Итоги:".center(30))
    print(f"{get_total(expenses)} - сумма расходов")
    print(f"{get_average(expenses)} - среднее по расходам")
    print("*" * 30)


while True:
    menu_input = input(MENU_TEXT).strip()
    match menu_input:
        case "1":
            add_expense(EXPENSES_LIST)
        case "2":
            show_all_expenses(EXPENSES_LIST)
        case "3":
            print(get_total(EXPENSES_LIST))
        case "4":
            print(get_average(EXPENSES_LIST))
        case "5":
            delete_expense(EXPENSES_LIST)
        case "6":
            print_report(EXPENSES_LIST)
        case "7":
            print("Всего доброго!")
            break
        case _:
            print("Такой команды нет")
