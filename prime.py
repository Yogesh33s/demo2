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
