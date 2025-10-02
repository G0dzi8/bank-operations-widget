# Bank Operations Widget

Виджет для отображения и обработки банковских операций клиента с расширенными функциями работы с финансовыми данными.

## Цель проекта

Разработка бэкенд-компонента для личного кабинета банковского клиента, который предоставляет:
- Безопасное отображение номеров карт и счетов
- Удобное форматирование финансовой информации
- Эффективную фильтрацию и сортировку операций

## Установка и запуск

```bash
# Клонирование репозитория
git clone git@github.com:G0dzi8/bank-operations-widget.git

# Установка зависимостей
poetry install

# Активация виртуального окружения
poetry shell

# Запуск демонстрации
python main.py
```
# Использование

## Маскировка данных 
```python
from src.masks import get_mask_card_number, get_mask_account
from src.widget import mask_account_card

# Маскировка номера карты
print(get_mask_card_number("1234567812345678"))  # 1234 56** **** 5678

# Маскировка номера счета
print(get_mask_account("1234567890"))  # **7890

# Маскировка с указанием типа
print(mask_account_card("Visa Platinum 7000792289606361"))  # Visa Platinum 7000 79** **** 6361
print(mask_account_card("Счет 73654108430135874305"))  # Счет **4305
```
## Форматирование дат
```python
from src.widget import get_date

print(get_date("2024-03-11T02:26:18.671407"))  # 11.03.2024
```
## Обработка операций
```python
from src.processing import filter_by_state, sort_by_date

operations = [
    {"id": 1, "state": "EXECUTED", "date": "2024-01-15T10:30:00.000000"},
    {"id": 2, "state": "PENDING", "date": "2024-01-10T14:45:00.000000"}
]

# Фильтрация выполненных операций
executed = filter_by_state(operations)  # по умолчанию 'EXECUTED'

# Сортировка по дате (по убыванию)
sorted_ops = sort_by_date(executed)
```
# Тестирование 
## Запуск тестов
```bash
poetry run pytest tests/
```
## Проверка качества кода
```bash
# Flake8
poetry run flake8 src tests

# MyPy
poetry run mypy src tests

# Форматирование
poetry run black src tests
poetry run isort src tests
```

