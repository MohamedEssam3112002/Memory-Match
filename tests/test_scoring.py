import pytest
from unittest.mock import Mock

from Core.game import Difficulty
from Core.scoring import scoring


@pytest.mark.parametrize(
    "difficulty, matched_pairs, attempts, repeated_clicks, "
    "elapsed_time, expected_score",
    [
        (Difficulty.EASY, 0, 0, 0, 0, 0),
        (Difficulty.EASY, 3, 5, 1, 30, 250),
        (Difficulty.MEDIUM, 2, 3, 0, 10, 285),
        (Difficulty.HARD, 2, 4, 2, 10, 360),
        (Difficulty.EASY, 6, 6, 0, 0, 600),
        (Difficulty.EASY, 1, 3, 0, 10, 80),
        (Difficulty.EASY, 1, 3, 1, 10, 70),
        (Difficulty.EASY, 1, 3, 2, 10, 60),
        (Difficulty.EASY, 1, 1, 0, 10.9, 90),
        (Difficulty.EASY, 1, 10, 10, 20, 0)
    ],
    ids=[
        "Initial Score",
        "Easy Score",
        "Medium Score",
        "Hard Score",
        "Perfect Game Score",
        "No Repeated Clicks",
        "One Repeated Click",
        "Two Repeated Clicks",
        "Fractional Elapsed Time",
        "Negative Score Prevention"
    ]
)
def test_scoring(
    difficulty, matched_pairs, attempts, repeated_clicks,
    elapsed_time, expected_score
):
    """Verify score calculation for different game statistics."""

    # Simulate game statistics without playing an actual game.
    game = Mock(
        difficulty=difficulty,
        matched_pairs=matched_pairs,
        attempts=attempts,
        repeated_clicks=repeated_clicks,
        elapsed_time=elapsed_time
    )

    score = scoring(game)

    assert score == expected_score