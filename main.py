from src.masks import get_mask_card_number, get_mask_account


def main() -> None:
    """Основная функция для демонстрации работы модуля."""
    # Примеры использования
    card_number = "1234567812345678"
    account_number = "1234567890"

    masked_card = get_mask_card_number(card_number)
    masked_account = get_mask_account(account_number)

    print(f"Маскировка карты: {masked_card}")
    print(f"Маскировка счета: {masked_account}")


if __name__ == "__main__":
    main()
