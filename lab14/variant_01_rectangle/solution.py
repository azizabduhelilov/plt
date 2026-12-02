def rectangle_area(a, b):
    """Return rectangle area. Both sides must be positive numbers."""
    if (isinstance(a, bool) or isinstance(b, bool)
            or not isinstance(a, (int, float))
            or not isinstance(b, (int, float))
            or a <= 0 or b <= 0):
        raise ValueError("Стороны должны быть положительными числами")
    return a * b
