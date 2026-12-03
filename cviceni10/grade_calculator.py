def calculate_grade(score: int) -> str:
    """Convert a numeric score (0-100) to a letter grade.

    Grading scale:
        90-100 -> 'A'
        80-89  -> 'B'
        70-79  -> 'C'
        60-69  -> 'D'
        0-59   -> 'F'

    Raises ValueError if score is not an int or is outside 0-100.
    """
    if not isinstance(score, int):
        raise ValueError("Score must be an integer")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"