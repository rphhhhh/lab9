# Лабораторная работа №9, вариант 8. Часть 1: Sequence_2
# an = 4 + 0.3*a(n-1), a0 = 1;  bn = 2.5 * 0.5^n;  специальная: Фибоначчи;  func = cos(x)
import math  # для math.cos
import operator  # для умножения в accumulate
from itertools import accumulate  # накопление сумм и произведений
from typing import Callable  # для аннотации Callable


class SequenceAnalyzer:  # класс для работы с числовыми последовательностями
    def __init__(self, elements: list[float], name: str = "Sequence"):  # конструктор
        self.elements: list[float] = [float(x) for x in elements]  # копия списка, всё во float
        self.name: str = name  # имя последовательности

    def __len__(self) -> int:  # количество элементов
        return len(self.elements)

    def __getitem__(self, index: int | slice) -> "float | SequenceAnalyzer":  # доступ по индексу
        if isinstance(index, slice):  # если взяли срез
            return self.__class__(self.elements[index], f"{self.name}_slice")  # возвращаем новый объект
        return self.elements[index]  # иначе просто элемент

    def __str__(self) -> str:  # красивый вывод
        e = self.elements
        parts = e if len(e) <= 10 else e[:5] + ["..."] + e[-2:]  # если больше 10: 5 первых, ..., 2 последних
        return "[" + ", ".join(map(str, parts)) + "]"

    # ---------- альтернативные конструкторы ----------
    @classmethod
    def from_formula(cls, formula: Callable, n: int) -> "SequenceAnalyzer":  # из формулы formula(k)
        return cls([formula(k) for k in range(n)], name="Formula")  # cls(...), а не имя класса

    @classmethod
    def geometric(cls, a: float, q: float, n: int) -> "SequenceAnalyzer":  # геометрическая прогрессия
        return cls([a * q ** k for k in range(n)], name=f"Geometric(a={a}, q={q})")

    @classmethod
    def special_sequence(cls, n: int) -> "SequenceAnalyzer":  # вариант 2: Фибоначчи
        elements: list[float] = []
        a, b = 1, 1  # первые два числа 1, 1 (как в примере из методички)
        for _ in range(n):  # n раз
            elements.append(a)  # добавляем текущее число
            a, b = b, a + b  # сдвигаем пару вперёд
        return cls(elements, name="Fibonacci")

    # ---------- методы анализа (возвращают НОВЫЙ объект) ----------
    def partial_sums(self) -> "SequenceAnalyzer":  # частичные суммы
        return self.__class__(list(accumulate(self.elements)), f"{self.name}_sums")  # self.__class__ для наследников

    def ratios(self) -> "SequenceAnalyzer":  # отношения соседних: R_k = a(k+1) / a(k)
        e = self.elements
        res = [y / x if x != 0 else float("inf") for x, y in zip(e, e[1:])]  # при делении на 0 даём inf
        return self.__class__(res, f"{self.name}_ratios")

    def apply_function(self, func: Callable) -> "SequenceAnalyzer":  # функция к каждому элементу
        return self.__class__([func(x) for x in self.elements], f"{self.name}_{func.__name__}")

    def partial_products(self) -> "SequenceAnalyzer":  # частичные произведения
        return self.__class__(list(accumulate(self.elements, operator.mul)), f"{self.name}_products")


def arithmetic_formula(k: int, a0: float = 1.0) -> float:  # a_k = 4 + 0.3 * a_(k-1), a_0 = 1
    value = a0  # начинаем с a0
    for _ in range(k):  # k раз применяем рекуррентную формулу
        value = 4 + 0.3 * value
    return value


def read_positive_int(prompt: str) -> int:  # считывание числа с консоли
    while True:  # пока не введут нормально
        try:
            value = int(input(prompt))
            if value > 0:  # нужно положительное
                return value
        except ValueError:  # если ввели не число
            pass
        print("Нужно ввести целое положительное число!")


if __name__ == "__main__":
    print("=== 4.1. Арифметическая прогрессия an = 4 + 0.3*a(n-1), a0 = 1 ===")
    K = read_positive_int("Введите K: ")  # верхняя граница
    a = SequenceAnalyzer.from_formula(arithmetic_formula, K + 1)  # K+1 членов
    print("Последовательность an:", a)
    R = a.ratios()[0:K]  # отношения и срез [0:K]
    print("Отношения Rn:", R)
    print("Сумма Rn (partial_sums):", R.partial_sums()[-1])  # последний элемент частичных сумм

    print("\n=== 4.2. Геометрическая прогрессия bn = 2.5 * 0.5^n ===")
    N = read_positive_int("Введите N: ")  # сколько членов
    b = SequenceAnalyzer.geometric(2.5, 0.5, N)
    print("Последовательность bn:", b)
    print("cos(bn):", b.apply_function(math.cos))  # применяем cos
    print(f"Сумма первых {N} членов bn:", b.partial_sums()[N - 1])

    print("\n=== 4.3. Последовательность Фибоначчи ===")
    N = read_positive_int("Введите N: ")
    c = SequenceAnalyzer.special_sequence(N)
    print(f"Первые {N} членов:", c)
    print("Произведение членов (partial_products):", c.partial_products()[-1])
