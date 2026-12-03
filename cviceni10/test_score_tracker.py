import pytest
from score_tracker import ScoreTracker


@pytest.fixture
def tracker() -> ScoreTracker:
    return ScoreTracker()


def test_empty_tracker(tracker: ScoreTracker) -> None:
    assert tracker.get_count() == 0
    with pytest.raises(ValueError):
        tracker.get_average()
    with pytest.raises(ValueError):
        tracker.get_highest()


def test_single_score(tracker: ScoreTracker) -> None:
    tracker.add_score(85.0)
    assert tracker.get_count() == 1
    assert tracker.get_average() == pytest.approx(85.0)
    assert tracker.get_highest() == pytest.approx(85.0)


def test_multiple_scores(tracker: ScoreTracker) -> None:
    tracker.add_score(70.0)
    tracker.add_score(95.0)
    tracker.add_score(75.0)
    assert tracker.get_count() == 3
    assert tracker.get_average() == pytest.approx(80.0)
    assert tracker.get_highest() == pytest.approx(95.0)


def test_reset(tracker: ScoreTracker) -> None:
    tracker.add_score(60.0)
    tracker.add_score(90.0)
    tracker.reset()
    assert tracker.get_count() == 0
    with pytest.raises(ValueError):
        tracker.get_average()
    with pytest.raises(ValueError):
        tracker.get_highest()


def test_negative_score_raises_value_error(tracker: ScoreTracker) -> None:
    with pytest.raises(ValueError):
        tracker.add_score(-1.0)