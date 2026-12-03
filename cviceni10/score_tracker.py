class ScoreTracker:
    """Tracks scores and computes statistics."""

    def __init__(self):
        """Create an empty tracker."""
        raise NotImplementedError

    def add_score(self, score: float) -> None:
        """Add a score. Raises ValueError if score is negative."""
        raise NotImplementedError

    def get_average(self) -> float:
        """Return the average of all scores. Raises ValueError if empty."""
        raise NotImplementedError

    def get_highest(self) -> float:
        """Return the highest score. Raises ValueError if empty."""
        raise NotImplementedError

    def get_count(self) -> int:
        """Return the number of scores added."""
        raise NotImplementedError

    def reset(self) -> None:
        """Remove all scores."""
        raise NotImplementedError