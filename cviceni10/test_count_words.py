from text_utils import count_words


# Věta 1: "Count the number of words in text."
def test_count_words_in_text():
    assert count_words("The quick brown fox") == 4


# Věta 2: "Words are separated by whitespace."
def test_words_separated_by_whitespace():
    assert count_words("one\ttwo\nthree\rfour") == 4


# Věta 3: "Several consecutive spaces count as a single separator."
def test_consecutive_spaces_as_single_separator():
    assert count_words("alpha    beta     gamma") == 3


# Věta 4: "An empty string has 0 words."
def test_empty_string_has_zero_words():
    assert count_words("") == 0


# Příklad 1: count_words("hello world") -> 2
def test_example_hello_world():
    assert count_words("hello world") == 2


# Příklad 2: count_words("  hello   world  ") -> 2
def test_example_multiple_and_surrounding_spaces():
    assert count_words("  hello   world  ") == 2


# Příklad 3: count_words("") -> 0
def test_example_empty_string():
    assert count_words("") == 0