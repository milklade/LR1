
def validate_integer(value, field_name, minimum):
    """Проверяет целое число и его минимальное значение."""
    if not isinstance(value, int) or isinstance(value, bool):
        raise ValueError(f"{field_name} должно быть целым числом.")

    if value < minimum:
        raise ValueError(
            f"{field_name} должно быть не меньше {minimum}."
        )


def validate_name(value, field_name):
    """Проверяет, что строковое поле не пустое."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Поле '{field_name}' не может быть пустым.")


def validate_person_name(value, field_name):
    validate_name(value, field_name)
    if not all(char.isalpha() or char in " -’'" for char in value.strip()) or not value.strip()[0].isalpha():
        raise ValueError(f"{field_name}: ожидается имя из букв.")


def validate_phone(value):
    """Проверяет формат телефона."""
    if not isinstance(value, str):
        raise ValueError("Телефон должен быть строкой.")

    digits = "".join(char for char in value if char.isdigit())

    if not 10 <= len(digits) <= 15:
        raise ValueError("Телефон должен содержать от 10 до 15 цифр.")

    allowed_chars = set("+0123456789 -()")

    if any(char not in allowed_chars for char in value):
        raise ValueError("Телефон содержит недопустимые символы.")


def normalize_phone(value):
    validate_phone(value)
    return ''.join(char for char in value if char.isdigit())


def format_short_name(surname, first_name, patronymic):
    return f"{surname} {first_name[0]}. {patronymic[0]}."


def validate_short_name(value):
    import re
    validate_name(value, "Фамилия и инициалы")
    if not re.fullmatch(r".+\s[^\W\d_]\.\s[^\W\d_]\.", value.strip()):
        raise ValueError("Ожидается формат: Иванов И. П.")
