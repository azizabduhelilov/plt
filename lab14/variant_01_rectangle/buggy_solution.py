def rectangle_area(a, b):
    # Исходный дефект: abs() скрывает отрицательную сторону.
    if a == 0 or b == 0:
        raise ValueError("Стороны не должны быть равны нулю")
    return abs(a) * abs(b)
