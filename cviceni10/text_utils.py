
def count_words(text: str) -> int:
    """Count the number of words in text.

    Words are separated by whitespace. Several consecutive spaces
    count as a single separator. An empty string has 0 words.

    Examples:
        count_words("hello world") -> 2
        count_words("  hello   world  ") -> 2
        count_words("") -> 0
    """
    return len(text.split())