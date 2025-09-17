def get_mask_card_number(card_number: str) -> str:
    """
    Маскирует номер банковской карты по формату XXXX XX** **** XXXX.

    Args:
        card_number: Номер карты в виде строки из 16 цифр

    Returns:
        str: Замаскированный номер карты

    Examples:
        >>> get_mask_card_number("1234567812345678")
        '1234 56** **** 5678'
    """
    if len(card_number) != 16 or not card_number.isdigit():
        raise ValueError("Номер карты должен содержать 16 цифр")

    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"


def get_mask_account(account_number: str) -> str:
    """
    Маскирует номер банковского счета по формату **XXXX.

    Args:
        account_number: Номер счета в виде строки (минимум 4 цифры)

    Returns:
        str: Замаскированный номер счета

    Examples:
        >>> get_mask_account("1234567890")
        '**7890'
    """
    if len(account_number) < 4 or not account_number.isdigit():
        raise ValueError("Номер счета должен содержать минимум 4 цифры")

    return f"**{account_number[-4:]}"
