"""Лабораторная работа №3."""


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
    for x in Countdown(5):
        print(x, end=" ")
    print()


# Задание 5. Собственный генератор
def fibonacci(n):
    a, b = 0, 1

    for _ in range(n):
        yield a
        a, b = b, a + b


def task_5():
    for num in fibonacci(5):
        print(num, end=" ")
    print()

if __name__ == "__main__":
    task_5()
