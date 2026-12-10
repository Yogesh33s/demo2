def count_vowels(text: str) -> int:
    """Count the number of vowels in a string."""
    # Bug: only lowercase vowels are listed, so uppercase vowels like 'A', 'E', 'I', 'O', 'U' are missed
    # Fix: include uppercase vowels or check text.lower()
    vowels = "aeiou"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count
