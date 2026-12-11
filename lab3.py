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

if __name__ == "__main__":
    task_3()
