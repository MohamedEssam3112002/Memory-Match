from .game import Difficulty


POINTS_PER_PAIR = {
    Difficulty.EASY: 100,
    Difficulty.MEDIUM: 150,
    Difficulty.HARD: 200
}

WRONG_ATTEMPT_PENALTY = 5
REPEATED_CLICK_PENALTY = 10


def scoring(game):
    """Calculate the score based on matches, mistakes, and elapsed time."""
    difficulty = game.difficulty
    attempts = game.attempts
    elapsed_time = game.elapsed_time
    matched_pairs = game.matched_pairs
    repeated_clicks = game.repeated_clicks

    wrong_attempts = attempts - matched_pairs

    rewards = matched_pairs * POINTS_PER_PAIR[difficulty]

    # Penalize mismatches and repeated selections while encouraging exploration.
    penalties = (
        wrong_attempts * WRONG_ATTEMPT_PENALTY
        + repeated_clicks * REPEATED_CLICK_PENALTY
        + int(elapsed_time)
    )

    return max(0, rewards - penalties)