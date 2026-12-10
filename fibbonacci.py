def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed: 0, 1, 1, 2, 3, 5...)."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 0  # Intentional bug: should return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
