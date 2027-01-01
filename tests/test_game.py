import pytest
import time
from unittest.mock import patch
from Core.game import Game, Difficulty, Result
from Core.board import Board
from Core.card import CardState


@pytest.fixture
def easy_game():
    """Create a game with easy difficulty."""
    difficulty = Difficulty(0)
    return Game(difficulty)


@pytest.fixture
def medium_game():
    """Create a game with medium difficulty."""
    difficulty = Difficulty(1)
    return Game(difficulty)


@pytest.fixture
def hard_game():
    """Create a game with hard difficulty."""
    difficulty = Difficulty(2)
    return Game(difficulty)


def fake_shuffle(values):
    """Sort card values to create predictable adjacent pairs."""
    values.sort()


@pytest.fixture
def simple_game():
    """Create an easy game with a predictable card arrangement."""
    difficulty = Difficulty(0)

    with patch('Core.board.random.shuffle') as shuffling_mock:
        shuffling_mock.side_effect = fake_shuffle
        return Game(difficulty)


def test_invalid_difficulty_enum():
    """Verify that an unavailable difficulty value is rejected."""
    with pytest.raises(ValueError):
        difficulty = Difficulty(3)


def test_invalid_game():
    """Verify that a game cannot use an invalid difficulty."""
    with pytest.raises(ValueError):
        game = Game(3)


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('attempts', 0),
        ('elapsed_time', 0),
        ('matched_pairs', 0),
        ('remaining_pairs', 6),
        ('is_finished', False),
        ('difficulty', Difficulty.EASY),
        ('repeated_clicks', 0)
    ],
    ids=[
        'Easy Game Attempts',
        'Easy Game Elapsed Time',
        'Easy Game Matched Pairs',
        'Easy Game Remaining Pairs',
        'Easy Game Is Finished',
        'Easy Game Difficulty',
        'Easy Game Repeated Clicks'
    ]
)
def test_easy_game_initial_attributes(easy_game, attribute, value):
    """Verify the initial attributes of an easy game."""
    result = getattr(easy_game, attribute)
    assert result == value


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('attempts', 0),
        ('elapsed_time', 0),
        ('matched_pairs', 0),
        ('remaining_pairs', 8),
        ('is_finished', False),
        ('difficulty', Difficulty.MEDIUM),
        ('repeated_clicks', 0)
    ],
    ids=[
        'Medium Game Attempts',
        'Medium Game Elapsed Time',
        'Medium Game Matched Pairs',
        'Medium Game Remaining Pairs',
        'Medium Game Is Finished',
        'Medium Game Difficulty',
        'Medium Game Repeated Clicks'
    ]
)
def test_medium_game_initial_attributes(medium_game, attribute, value):
    """Verify the initial attributes of a medium game."""
    result = getattr(medium_game, attribute)
    assert result == value


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('attempts', 0),
        ('elapsed_time', 0),
        ('matched_pairs', 0),
        ('remaining_pairs', 12),
        ('is_finished', False),
        ('difficulty', Difficulty.HARD),
        ('repeated_clicks', 0)
    ],
    ids=[
        'Hard Game Attempts',
        'Hard Game Elapsed Time',
        'Hard Game Matched Pairs',
        'Hard Game Remaining Pairs',
        'Hard Game Is Finished',
        'Hard Game Difficulty',
        'Medium Game Repeated Clicks'
    ]
)
def test_hard_game_initial_attributes(hard_game, attribute, value):
    """Verify the initial attributes of a hard game."""
    result = getattr(hard_game, attribute)
    assert result == value


@pytest.mark.parametrize(
    "game, row, col",
    [
        ('easy_game', 3, 4),
        ('medium_game', 4, 4),
        ('hard_game', 4, 6)
    ],
    ids=[
        'Easy Game Dimensions',
        'Medium Game Dimensions',
        'Hard Game Dimensions'
    ]
)
def test_board(request, game, row, col):
    """Verify the board dimensions for each difficulty."""
    the_game = request.getfixturevalue(game)
    board = the_game.board

    assert type(board) == Board
    assert board.rows == row
    assert board.cols == col


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('attempts', 2),
        ('elapsed_time', 3),
        ('matched_pairs', 4),
        ('is_finished', False),
        ('difficulty', Difficulty.EASY),
        ('board', Board(2, 4)),
        ('remaining_pairs', 2),
        ('repeated_clicks', 5)
    ],
    ids=[
        'Changing Game Attempts',
        'Changing Game Elapsed Time',
        'Changing Game Matched Pairs',
        'Changing Game Is Finished',
        'Changing Game Difficulty',
        'Changing Board Dimensions',
        'Changing Remaining Pairs',
        'Changing Repeated Clicks'
    ]
)
def test_changing_attributes(easy_game, attribute, value):
    """Verify that game properties are read-only."""
    with pytest.raises(AttributeError):
        setattr(easy_game, attribute, value)


@pytest.mark.parametrize(
    "row, col, expected_error, expected_message",
    [
        (3.5, 5, TypeError, "Rows and columns must be integers"),
        (3, 5.5, TypeError, "Rows and columns must be integers"),
        (6, 1, IndexError, "Card position out of range"),
        (1, 6, IndexError, "Card position out of range"),
        (-2, 1, IndexError, "Card position out of range"),
        (1, -2, IndexError, "Card position out of range")
    ],
    ids=[
        "Non Integer Row",
        "Non Integer Column",
        "Row Out of Range",
        "Column Out of Range",
        "Negative Row",
        "Negative Column"
    ]
)
def test_invalid_card_selection(
    easy_game, row, col, expected_error, expected_message
):
    """Verify that invalid card positions are rejected."""
    with pytest.raises(expected_error, match=expected_message):
        easy_game.select_card(row, col)


def test_valid_card_selection(easy_game):
    """Verify that the first card selection starts the game."""
    board = easy_game.board
    card = board.get_card(1, 2)

    assert card.state == CardState.HIDDEN

    result = easy_game.select_card(1, 2)

    assert card.state == CardState.REVEALED
    assert result == Result.REVEALED
    assert easy_game.attempts == 0

    time.sleep(0.1)
    assert easy_game.elapsed_time > 0

    # A single revealed card should remain visible.
    easy_game.hide_mismatched_cards()
    assert card.state == CardState.REVEALED


def test_selecting_same_card_twice(easy_game):
    """Verify that the same card cannot be selected twice."""
    easy_game.select_card(1, 2)

    with pytest.raises(ValueError, match="Can not select the same card twice"):
        easy_game.select_card(1, 2)


def test_selecting_three_cards(simple_game):
    """Verify that a third card cannot be revealed."""

    # Select two cards with different values.
    simple_game.select_card(1, 2)
    simple_game.select_card(2, 2)

    with pytest.raises(ValueError, match="Can not reveal more than 2 cards"):
        simple_game.select_card(0, 2)


def test_match(simple_game):
    """Verify matching cards and the resulting game statistics."""
    board = simple_game.board

    simple_game.select_card(0, 0)
    card1 = board.get_card(0, 0)

    result2 = simple_game.select_card(0, 1)
    card2 = board.get_card(0, 1)

    assert card1.value == card2.value
    assert result2 == Result.MATCHED
    assert card1.state == CardState.MATCHED
    assert card2.state == CardState.MATCHED
    assert simple_game.attempts == 1
    assert simple_game.matched_pairs == 1
    assert simple_game.remaining_pairs == 5
    assert simple_game.is_finished is False

    # A matched card cannot be selected again.
    with pytest.raises(ValueError, match="This card is already matched"):
        simple_game.select_card(0, 0)


def test_mismatch(simple_game):
    """Verify that mismatched cards remain visible until hidden."""
    board = simple_game.board

    simple_game.select_card(0, 0)
    card1 = board.get_card(0, 0)

    result2 = simple_game.select_card(0, 2)
    card2 = board.get_card(0, 2)

    assert card1.value != card2.value
    assert result2 == Result.MISMATCHED
    assert card1.state == CardState.REVEALED
    assert card2.state == CardState.REVEALED

    simple_game.hide_mismatched_cards()

    assert card1.state == CardState.HIDDEN
    assert card2.state == CardState.HIDDEN
    assert simple_game.attempts == 1
    assert simple_game.matched_pairs == 0
    assert simple_game.remaining_pairs == 6
    assert simple_game.is_finished is False


def test_finished_game(simple_game):
    """Verify game completion, final statistics, and timer behavior."""
    board = simple_game.board

    # Select all adjacent matching pairs.
    for i in range(board.rows):
        for j in range(board.cols):
            simple_game.select_card(i, j)

            if i == 0 and j == 1:
                time1 = simple_game.elapsed_time
                time.sleep(0.1)

    assert simple_game.is_finished is True
    assert simple_game.attempts == 6
    assert simple_game.matched_pairs == 6
    assert simple_game.remaining_pairs == 0

    time2 = simple_game.elapsed_time
    assert time2 > time1

    # The final elapsed time should remain unchanged.
    time.sleep(0.1)
    time3 = simple_game.elapsed_time
    assert time3 == time2

    # Further selections are ignored after completion.
    final_result = simple_game.select_card(0, 0)
    assert final_result is None

def test_repeated_clicks(simple_game):
    """Verify repeated selections across mismatched attempts."""

    # Two previously unseen cards.
    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)

    assert simple_game.repeated_clicks == 0
    simple_game.hide_mismatched_cards()

    # One previously revealed card and one new card.
    simple_game.select_card(0, 0)
    simple_game.select_card(1, 0)

    assert simple_game.repeated_clicks == 1
    simple_game.hide_mismatched_cards()

    # Two previously revealed cards.
    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)

    assert simple_game.repeated_clicks == 3
    simple_game.hide_mismatched_cards()

def test_tracking_individual_cards(simple_game):
    """Verify that cards with equal values are tracked independently."""

    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)
    simple_game.hide_mismatched_cards()

    # Select different cards with the same values.
    simple_game.select_card(0, 1)
    simple_game.select_card(0, 3)

    assert simple_game.repeated_clicks == 0

def test_match_does_not_increase_repeated_clicks(simple_game):
    """Verify that successful matches do not increase repeated clicks."""

    # Reveal both pairs through mismatched attempts.
    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)
    simple_game.hide_mismatched_cards()

    simple_game.select_card(0, 1)
    simple_game.select_card(0, 3)
    simple_game.hide_mismatched_cards()

    # Repeat a previous mismatch.
    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)
    simple_game.hide_mismatched_cards()

    assert simple_game.repeated_clicks == 2

    # Match two previously revealed cards.
    simple_game.select_card(0, 0)
    result = simple_game.select_card(0, 1)

    assert result == Result.MATCHED
    assert simple_game.repeated_clicks == 2

def test_incomplete_attempt_repeated_clicks(simple_game):
    """Verify that incomplete attempts do not increase repeated clicks."""

    simple_game.select_card(0, 0)
    simple_game.select_card(0, 2)
    simple_game.hide_mismatched_cards()

    simple_game.select_card(0, 0)

    assert simple_game.repeated_clicks == 0