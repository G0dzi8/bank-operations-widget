from datetime import datetime
from typing import List, Dict, Any, Optional


def filter_by_state(operations: List[Dict[str, Any]], state: str = "EXECUTED") -> List[Dict[str, Any]]:
    """
    Фильтрует операции по статусу.

    Args:
        operations: Список словарей с данными операций
        state: Статус операций для фильтрации (по умолчанию 'EXECUTED')

    Returns:
        List[Dict[str, Any]]: Отфильтрованный список операций

    Examples:
        >>> operations = [
        ...     {'id': 1, 'state': 'EXECUTED'},
        ...     {'id': 2, 'state': 'PENDING'}
        ... ]
        >>> filter_by_state(operations)
        [{'id': 1, 'state': 'EXECUTED'}]
    """
    return [operation for operation in operations if operation.get("state") == state]


def sort_by_date(operations: List[Dict[str, Any]], reverse: bool = True) -> List[Dict[str, Any]]:
    """
    Сортирует операции по дате.

    Args:
        operations: Список словарей с данными операций
        reverse: Порядок сортировки (True - по убыванию, False - по возрастанию)

    Returns:
        List[Dict[str, Any]]: Отсортированный список операций

    Examples:
        >>> operations = [
        ...     {'date': '2024-01-01T12:00:00.000000'},
        ...     {'date': '2024-01-02T12:00:00.000000'}
        ... ]
        >>> sort_by_date(operations)
        [{'date': '2024-01-02T12:00:00.000000'}, {'date': '2024-01-01T12:00:00.000000'}]
    """
    return sorted(
        operations,
        key=lambda x: datetime.fromisoformat(x["date"]),
        reverse=reverse
    )
