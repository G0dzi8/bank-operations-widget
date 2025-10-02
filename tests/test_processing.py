import pytest
from src.processing import filter_by_state, sort_by_date


def test_filter_by_state() -> None:
    """Тестирование фильтрации операций по статусу."""
    operations = [
        {"id": 1, "state": "EXECUTED"},
        {"id": 2, "state": "PENDING"},
        {"id": 3, "state": "EXECUTED"},
        {"id": 4, "state": "CANCELED"}
    ]

    # Фильтрация по EXECUTED (по умолчанию)
    result = filter_by_state(operations)
    assert len(result) == 2
    assert all(op["state"] == "EXECUTED" for op in result)

    # Фильтрация по PENDING
    result = filter_by_state(operations, "PENDING")
    assert len(result) == 1
    assert result[0]["state"] == "PENDING"


def test_sort_by_date() -> None:
    """Тестирование сортировки операций по дате."""
    operations = [
        {"date": "2024-01-01T12:00:00.000000"},
        {"date": "2024-01-03T12:00:00.000000"},
        {"date": "2024-01-02T12:00:00.000000"}
    ]

    # Сортировка по убыванию (по умолчанию)
    result_desc = sort_by_date(operations)
    assert result_desc[0]["date"] == "2024-01-03T12:00:00.000000"
    assert result_desc[1]["date"] == "2024-01-02T12:00:00.000000"
    assert result_desc[2]["date"] == "2024-01-01T12:00:00.000000"

    # Сортировка по возрастанию
    result_asc = sort_by_date(operations, False)
    assert result_asc[0]["date"] == "2024-01-01T12:00:00.000000"
    assert result_asc[2]["date"] == "2024-01-03T12:00:00.000000"


def test_sort_by_date_empty() -> None:
    """Тестирование сортировки пустого списка."""
    assert sort_by_date([]) == []
