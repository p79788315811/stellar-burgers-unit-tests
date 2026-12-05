# Задание 1: Юнит-тесты

Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers (диплом, часть 2, задание 1).

Код программы (`praktikum`) взят из официальной заготовки и не менялся.

## Реализованные сценарии

Созданы юнит-тесты, покрывающие классы `Bun`, `Burger`, `Ingredient`, `Database`.

Процент покрытия 100% (отчёт: `htmlcov/index.html`).

## Структура проекта

- `praktikum` — пакет, содержащий код программы (Bun, Burger, Ingredient, Database, ingredient_types);
- `tests` — пакет, содержащий тесты, разделённые по классам: `bun_test.py`, `burger_test.py`, `ingredient_test.py`, `database_test.py`.

## Запуск автотестов

**Установка зависимостей**

> `pip install -r requirements.txt`

**Запуск автотестов и создание HTML-отчёта о покрытии**

> `pytest --cov=praktikum --cov-report=html`