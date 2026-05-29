# Лабораторная работа 1 — отладка и тестирование

## Запуск программы

```bash
python app.py
```

## Запуск тестов

```bash
pytest -q
```

## Где поставить breakpoint

В файле `app.py` поставьте точку останова на строке:

```python
result = calculate_order(items, discount_percent=10, tax_percent=5, delivery=300)
```

После запуска в режиме отладки можно пошагово пройти внутрь функции `calculate_order` и посмотреть переменные `subtotal`, `discount`, `tax`, `total`.
