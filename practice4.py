"""Три функции с документацией параметров, результата и исключений."""


def rectangle_area(width, height):
    """Вычислить площадь прямоугольника.

    @param width: Ширина прямоугольника.
    @type width: int или float
    @param height: Высота прямоугольника.
    @type height: int или float
    @return: Площадь прямоугольника.
    @rtype: int или float
    @raise ValueError: Если хотя бы одна сторона неположительна.
    """
    if width <= 0 or height <= 0:
        raise ValueError("Стороны должны быть положительными")
    return width * height


def average(numbers):
    """Вычислить среднее арифметическое списка чисел.

    @param numbers: Непустой список чисел.
    @type numbers: list
    @return: Среднее арифметическое.
    @rtype: float
    @raise ValueError: Если список пуст.
    """
    if not numbers:
        raise ValueError("Список не должен быть пустым")
    return sum(numbers) / len(numbers)


def get_element(items, index):
    """Получить элемент списка по неотрицательному индексу.

    @param items: Список элементов.
    @type items: list
    @param index: Индекс от нуля до длины списка минус один.
    @type index: int
    @return: Элемент с указанным индексом.
    @rtype: object
    @raise IndexError: Если индекс вне допустимых границ.
    """
    if index < 0 or index >= len(items):
        raise IndexError("Индекс вне границ списка")
    return items[index]
