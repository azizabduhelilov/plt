RUSSIAN_VOWELS = set("аеёиоуыэюя")

def count_vowels(text):
    """Count Russian vowels in a string, ignoring letter case."""
    if not isinstance(text, str):
        raise ValueError("Ожидается строка")
    return sum(1 for char in text.lower() if char in RUSSIAN_VOWELS)
