import pytest
from src.masks import get_mask_card_number, get_mask_account


def test_get_mask_card_number() -> None:
    """Тестирование маскировки номера карты."""
    assert get_mask_card_number("1234567812345678") == "1234 56** **** 5678"
    assert get_mask_card_number("1111222233334444") == "1111 22** **** 4444"


def test_get_mask_card_number_invalid_input() -> None:
    """Тестирование обработки невалидных данных для номера карты."""
    with pytest.raises(ValueError):
        get_mask_card_number("12345678")
    with pytest.raises(ValueError):
        get_mask_card_number("abcdefghijklmnop")


def test_get_mask_account() -> None:
    """Тестирование маскировки номера счета."""
    assert get_mask_account("1234567890") == "**7890"
    assert get_mask_account("111122223333") == "**3333"


def test_get_mask_account_invalid_input() -> None:
    """Тестирование обработки невалидных данных для номера счета."""
    with pytest.raises(ValueError):
        get_mask_account("123")
    with pytest.raises(ValueError):
        get_mask_account("abcde")
