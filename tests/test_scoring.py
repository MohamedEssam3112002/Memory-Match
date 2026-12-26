import pytest
from unittest.mock import Mock
from Core.game import Difficulty
from Core.scoring import scoring


@pytest.mark.parametrize(
    "difficulty, matched_pairs, attempts, elapsed_time, expected_score",
    [
        (Difficulty.EASY, 0, 0, 0, 0),
        (Difficulty.EASY, 3, 5, 30, 230),
        (Difficulty.MEDIUM, 2, 3, 10, 270),
        (Difficulty.HARD, 2, 3, 10, 370),
        (Difficulty.EASY, 1, 10, 20, 0)
    ],
    ids=[
        "Initial Score",
        "Easy Score",
        "Medium Score",
        "Hard Score",
        "Negative Score Prevention"
    ]
)
def test_scoring(
    difficulty, matched_pairs, attempts, elapsed_time, expected_score
):
    """Verify score calculation for different game statistics."""

    # Simulate game statistics without playing an actual game.
    game = Mock(
        difficulty=difficulty,
        matched_pairs=matched_pairs,
        attempts=attempts,
        elapsed_time=elapsed_time
    )

    score = scoring(game)

    assert score == expected_score