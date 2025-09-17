from src.masks import get_mask_card_number, get_mask_account
from src.widget import mask_account_card, get_date


def main() -> None:
    """Основная функция для демонстрации работы модулей."""
    print("=== Демонстрация маскировки ===")

    # Примеры использования оригинальных функций
    card_number = "1234567812345678"
    account_number = "1234567890"

    masked_card = get_mask_card_number(card_number)
    masked_account = get_mask_account(account_number)

    print(f"Маскировка карты: {masked_card}")
    print(f"Маскировка счета: {masked_account}")

    print("\n=== Демонстрация нового функционала ===")

    # Примеры использования новых функций из widget
    card_info = "Visa Platinum 7000792289606361"
    account_info = "Счет 73654108430135874305"
    date_string = "2024-03-11T02:26:18.671407"

    masked_card_info = mask_account_card(card_info)
    masked_account_info = mask_account_card(account_info)
    formatted_date = get_date(date_string)

    print(f"Маскировка карты с типом: {masked_card_info}")
    print(f"Маскировка счета с типом: {masked_account_info}")
    print(f"Форматированная дата: {formatted_date}")


if __name__ == "__main__":
    main()
