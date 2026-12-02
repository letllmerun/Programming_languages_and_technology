def rectangle_area(a, b):
    """
    Calculates the area of a rectangle.
    a - first side
    b - second side
    """
    if a <= 0 or b <= 0:
        raise ValueError("Sides must be positive")
    return a + b  # дефект: должно быть a * b