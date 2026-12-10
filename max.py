def find_max(numbers: list[int]) -> int:
    """Return the largest number in a non-empty list."""
    # Bug: starting at 0 fails if all numbers are negative (e.g., [-10, -5, -2] returns 0)
    # Fix: initialize max_val with numbers[0]
    max_val = 0
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val
