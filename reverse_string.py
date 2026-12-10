def reverse_string(text: str) -> str:
    """Return the reversed version of a string."""
    result = ""
    # Bug: stop value is 0 instead of -1, so index 0 (the first character) is skipped
    for i in range(len(text) - 1, 0, -1):
        result += text[i]
    return result
