# Stellar Burgers — юнит-тесты

Юнит-тесты класса `Burger` для приложения Stellar Burgers (диплом, часть 2, задание 1).

## Структура

- `src/burger.py` — тестируемый код: класс `Burger`.
- `data/burger.py` — вспомогательные модели `Bun`, `Ingredient`, `IngredientTypes`.
- `tests/test_burger.py` — юнит-тесты с моками и параметризацией.

## Запуск

```bash
pip install -r requirements.txt
pytest tests/ --cov=src --cov=data --cov-report=term-missing
```

Покрытие кода — 100%.