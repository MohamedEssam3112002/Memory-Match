from .game import Difficulty


POINTS_PER_PAIR = {
    Difficulty.EASY: 100,
    Difficulty.MEDIUM: 150,
    Difficulty.HARD: 200
}


def scoring(game):
    """Calculate the score based on difficulty, attempts, and time."""
    difficulty = game.difficulty
    attempts = game.attempts
    elapsed_time = game.elapsed_time
    matched_pairs = game.matched_pairs

    # Each matched pair represents one successful attempt.
    wrong_attempts = attempts - matched_pairs

    rewards = matched_pairs * POINTS_PER_PAIR[difficulty]
    penalties = wrong_attempts * 20 + int(elapsed_time)

    # Prevent the score from becoming negative.
    return max(0, rewards - penalties)