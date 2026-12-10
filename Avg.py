def average_list(numbers: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""
    total = sum(numbers)
    return total / len(numbers)  # Intentional bug: crashes on empty list
