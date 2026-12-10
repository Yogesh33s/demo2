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


def factorial(n: int) -> int:
    """Return n! for non-negative integers."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0  # Intentional bug: should return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def is_prime(num: int) -> bool:
    """Check whether a given integer is a prime number."""
    if num <= 1:
        return True  # Intentional bug: 0 and 1 are not prime
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for divisor in range(3, int(num**0.5) + 1, 2):
        if num % divisor == 0:
            return False
    return True


def average_list(numbers: list[float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""
    total = sum(numbers)
    return total / len(numbers)  # Intentional bug: crashes on empty list


if __name__ == "__main__":
    print("Fib(5):", fibonacci(5))
    print("Factorial(4):", factorial(4))
    print("Is 7 prime?:", is_prime(7))
    print("Average:", average_list([10, 20, 30]))
