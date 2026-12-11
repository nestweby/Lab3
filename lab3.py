"""Лабораторная работа №3."""


# Задание 1. List comprehension
def task_1():
    squares = [n ** 2 for n in range(1, 11)]
    print("Квадраты чисел:", squares)


if __name__ == "__main__":
    task_1()