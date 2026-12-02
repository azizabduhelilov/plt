def count_vowels(text):
    # Исходный дефект: буква ё пропущена в наборе.
    vowels = set("аеiouыэюя")
    return sum(1 for char in text.lower() if char in vowels)
