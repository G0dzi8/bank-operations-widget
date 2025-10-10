import pytest

from src.widget import get_date, mask_account_card


@pytest.fixture
def sample_account_info():
    return [
        "Visa Platinum 7000792289606361",
        "Maestro 7000792289606361",
        "Счет 73654108430135874305",
        "счет 12345678901234567890",
    ]


@pytest.fixture
def sample_dates():
    return ["2024-03-11T02:26:18.671407", "2023-12-31T23:59:59.999999", "2020-01-01T00:00:00.000000"]


class TestMaskAccountCard:
    @pytest.mark.parametrize(
        "account_info, expected",
        [
            ("Visa Platinum 7000792289606361", "Visa Platinum 7000 79** **** 6361"),
            ("Maestro 7000792289606361", "Maestro 7000 79** **** 6361"),
            ("Счет 73654108430135874305", "Счет **4305"),
            ("счет 12345678901234567890", "счет **7890"),
        ],
    )
    def test_mask_account_card_valid(self, account_info, expected):
        assert mask_account_card(account_info) == expected

    def test_mask_account_card_empty(self):
        with pytest.raises(IndexError):
            mask_account_card("")


class TestGetDate:
    @pytest.mark.parametrize(
        "date_string, expected",
        [
            ("2024-03-11T02:26:18.671407", "11.03.2024"),
            ("2023-12-31T23:59:59.999999", "31.12.2023"),
            ("2020-01-01T00:00:00.000000", "01.01.2020"),
        ],
    )
    def test_get_date_valid(self, date_string, expected):
        assert get_date(date_string) == expected

    @pytest.mark.parametrize(
        "invalid_date",
        [
            "invalid-date",
            "",
        ],
    )
    def test_get_date_invalid(self, invalid_date):
        with pytest.raises((ValueError, IndexError)):
            get_date(invalid_date)

    def test_get_date_without_time(self):
        # Дата без времени должна работать корректно
        result = get_date("2024-03-11")
        assert result == "11.03.2024"
