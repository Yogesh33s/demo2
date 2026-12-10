def is_palindrome(word: str) -> bool:
    """Check whether a word reads the same forwards and backwards."""
    cleaned = word.lower()
    left = 0
    right = len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        # Bug: right is never decremented, so it keeps comparing against the last character
        # Fix: add `right -= 1` here
    return True
