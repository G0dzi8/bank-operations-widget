import pytest

from src.masks import get_mask_account, get_mask_card_number


@pytest.fixture
def sample_card_numbers():
    """Фикстура с тестовыми номерами карт."""
    return ["1234567812345678", "1111222233334444", "5555666677778888"]


@pytest.fixture
def sample_account_numbers():
    """Фикстура с тестовыми номерами счетов."""
    return ["1234567890", "11112222333344445555", "99998888777766665555"]


class TestMaskCardNumber:
    """Тесты для маскировки номеров карт."""

    @pytest.mark.parametrize(
        "card_number, expected",
        [
            ("1234567812345678", "1234 56** **** 5678"),
            ("1111222233334444", "1111 22** **** 4444"),
            ("5555666677778888", "5555 66** **** 8888"),
        ],
    )
    def test_get_mask_card_number_valid(self, card_number, expected):
        """Тестирование валидных номеров карт."""
        assert get_mask_card_number(card_number) == expected

    @pytest.mark.parametrize(
        "invalid_card",
        [
            "12345678",  # слишком короткий
            "12345678123456789",  # слишком длинный
            "abcdefghijklmnop",  # не цифры
            "",  # пустая строка
        ],
    )
    def test_get_mask_card_number_invalid(self, invalid_card):
        """Тестирование невалидных номеров карт."""
        with pytest.raises(ValueError):
            get_mask_card_number(invalid_card)


class TestMaskAccount:
    """Тесты для маскировки номеров счетов."""

    @pytest.mark.parametrize(
        "account_number, expected",
        [
            ("1234567890", "**7890"),
            ("11112222333344445555", "**5555"),
            ("99998888777766665555", "**5555"),
        ],
    )
    def test_get_mask_account_valid(self, account_number, expected):
        """Тестирование валидных номеров счетов."""
        assert get_mask_account(account_number) == expected

    @pytest.mark.parametrize(
        "invalid_account",
        [
            "123",  # слишком короткий
            "abcde",  # не цифры
            "",  # пустая строка
        ],
    )
    def test_get_mask_account_invalid(self, invalid_account):
        """Тестирование невалидных номеров счетов."""
        with pytest.raises(ValueError):
            get_mask_account(invalid_account)
