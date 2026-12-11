"""Лабораторная работа №3."""

from decimal import Decimal
from fractions import Fraction
from datetime import datetime, date


# Задание 1. List comprehension — преобразование
def task_1():
    squares = [n ** 2 for n in range(1, 11)]
    print("Квадраты чисел:", squares)


# Задание 2. List comprehension — фильтрация
def task_2():
    numbers = [n for n in range(1, 20) if n % 2 == 0]
    print("Чётные числа:", numbers)


# Задание 3. List comprehension — работа со строками
def task_3():
    words = ["python", "Java", "c++", "Rust", "go"]
    result = [word.upper() for word in words if len(word) > 3]
    print("Исходный список:", words)
    print("Новый список:", result)


# Задание 4. Собственный итератор
class Countdown:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.n <= 0:
            raise StopIteration

        number = self.n
        self.n -= 1
        return number


def task_4():
    n = int(input("Введите число n: "))

    if n <= 0:
        print("Число должно быть положительным.")
        return

    for x in Countdown(n):
        print(x, end=" ")
    print()


# Задание 5. Собственный генератор
def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        yield a
        a, b = b, a + b


def task_5():
    n = int(input("Введите количество чисел n: "))

    if n <= 0:
        print("Число должно быть положительным.")
        return

    for num in fibonacci(n):
        print(num, end=" ")
    print()


# Задание 6. Decimal — финансовый калькулятор
def task_6():
    p = Decimal(input("Начальная сумма вклада (руб.): "))
    r = Decimal(input("Годовая процентная ставка (%): "))
    t = Decimal(input("Срок вклада (лет): "))

    if p <= 0 or r < 0 or t <= 0:
        print("Ошибка: некорректные данные.")
        return

    months = Decimal("12") * t

    s = p * (Decimal("1") + r / Decimal("1200")) ** months
    profit = s - p

    print(f"Итоговая сумма вклада: {s:.2f} руб.")
    print(f"Общая прибыль: {profit:.2f} руб.")


# Задание 7. Fraction — рациональные дроби
def task_7():
    a = Fraction(3, 4)
    b = Fraction(5, 6)

    print("Первая дробь:", a)
    print("Вторая дробь:", b)

    print("Сложение:", a + b)
    print("Вычитание:", a - b)
    print("Умножение:", a * b)
    print("Деление:", a / b)


# Задание 8. DateTime — текущая дата и время
def task_8():
    now = datetime.now().replace(microsecond=0)

    print("Текущая дата и время:", now)
    print("Текущая дата:", now.date())
    print("Текущее время:", now.time())


# Задание 9. DateTime — разница дат
def task_9():
    try:
        birthday = datetime.strptime(
            input("Введите дату рождения (ДД.ММ.ГГГГ): "),
            "%d.%m.%Y"
        ).date()
    except ValueError:
        print("Ошибка: некорректная дата.")
        return

    today = date.today()

    if birthday > today:
        print("Дата рождения не может быть в будущем.")
        return

    days_lived = (today - birthday).days

    year = today.year

    while True:
        try:
            next_birthday = birthday.replace(year=year)
        except ValueError:
            next_birthday = date(year, 2, 28)

        if next_birthday >= today:
            break

        year += 1

    days_left = (next_birthday - today).days

    print("Дата рождения:", birthday.strftime("%d.%m.%Y"))
    print("Сегодняшняя дата:", today.strftime("%d.%m.%Y"))
    print("Дней с момента рождения:", days_lived)
    print("Следующий день рождения:",
          next_birthday.strftime("%d.%m.%Y"))
    print("Дней до дня рождения:", days_left)


# Задание 10. DateTime — форматирование строк
def format_datetime(dt):
    months = [
        "января", "февраля", "марта",
        "апреля", "мая", "июня",
        "июля", "августа", "сентября",
        "октября", "ноября", "декабря"
    ]

    month = months[dt.month - 1]

    return (
        f"Сегодня {dt.day} {month} {dt.year} года, "
        f"время: {dt.hour:02d}:{dt.minute:02d}"
    )


def task_10():
    now = datetime.now()
    print(format_datetime(now))

# Главное меню программы
def main():
    tasks = {
        1: ("List comprehension — преобразование", task_1),
        2: ("List comprehension — фильтрация", task_2),
        3: ("List comprehension — строки", task_3),
        4: ("Итератор Countdown", task_4),
        5: ("Генератор Фибоначчи", task_5),
        6: ("Финансовый калькулятор Decimal", task_6),
        7: ("Рациональные дроби Fraction", task_7),
        8: ("Текущая дата и время", task_8),
        9: ("Разница дат", task_9),
        10: ("Форматирование даты и времени", task_10)
    }

    while True:
        print("\nЛАБОРАТОРНАЯ РАБОТА №3\n")

        for number, (name, func) in tasks.items():
            print(f"{number}. {name}")

        print("0. Выход")

        try:
            choice = int(input("\nВыберите задание: "))
        except ValueError:
            print("Ошибка: введите целое число.")
            continue

        if choice == 0:
            print("Программа завершена.")
            break

        if choice not in tasks:
            print("Такого задания не существует.")
            continue

        name, func = tasks[choice]

        print(f"\nЗадание {choice}: {name}")

        try:
            func()
        except (ValueError, ArithmeticError):
            print("Ошибка: некорректные данные.")

        print()


if __name__ == "__main__":
    main()
