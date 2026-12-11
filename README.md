# Практические работы по Python

Щербаков Елисей Антонович, БИБ263.

## Практика 1. Git

Создание локального репозитория, первый коммит, публикация на GitHub
и клонирование репозитория в другую папку.

## Практика 3. Тесты

`practice3.py` содержит деление с исключением и печать приветствия.
`test_practice3.py` проверяет результат, исключение и вызов `print`
с помощью `Mock` и `patch`.

Запуск из папки проекта:

```console
python -m unittest -v test_practice3
```

## Практика 4. Документация

`practice4.py` содержит три функции с docstring: площадь прямоугольника,
среднее арифметическое и получение элемента списка по индексу.

Готовая документация: откройте `documentation/practice4.html` в браузере.

Повторная генерация:

```console
python -m pip install pydoctor==25.10.1
python -m pydoctor --html-output documentation --docformat epytext practice4.py
```
