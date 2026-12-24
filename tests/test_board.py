import pytest
from collections import Counter
from unittest.mock import patch
from Core.board import Board
from Core.card import Card, CardState


@pytest.mark.parametrize(
    "rows, cols, expected_error, expected_message",
    [
        (3.5, 5, TypeError, "Rows and columns must be integers"),
        (-2, 4, ValueError, "Rows and columns must be positive"),
        (3, 0, ValueError, "Rows and columns must be positive"),
        (3, 3, ValueError, "Total number of cards must be even"),
        (12, 12, ValueError, "Not enough available values"),
    ],
    ids=[
        "Non Integer Number",
        "Negative Number",
        "Number = Zero",
        "Odd Number of Cards",
        "Not Enough Available Values"
    ]
)
def test_board_invalid_inputs(rows, cols, expected_error, expected_message):
    """Verify that invalid board dimensions are rejected."""
    with pytest.raises(expected_error, match=expected_message):
        Board(rows, cols)


@pytest.mark.parametrize("rows, cols", [(3, 4), (4, 4), (4, 6)])
def test_board_valid_inputs(rows, cols):
    """Verify board initialization with valid dimensions."""
    board = Board(rows, cols)

    assert board.rows == rows
    assert board.cols == cols


def test_changing_attribute_value():
    """Verify that board dimensions are read-only."""
    board = Board(6, 4)

    with pytest.raises(AttributeError):
        setattr(board, 'rows', 3)

    with pytest.raises(AttributeError):
        setattr(board, 'cols', 6)


@pytest.fixture
def cards():
    """Create a board and return all its cards as a flat list."""
    board = Board(2, 3)

    return [
        board.get_card(row, col)
        for row in range(board.rows)
        for col in range(board.cols)
    ]


def test_cards_type(cards):
    """Verify that all board elements are Card objects."""
    for card in cards:
        assert type(card) == Card


def test_cards_state(cards):
    """Verify that all generated cards are initially hidden."""
    for card in cards:
        assert card.state == CardState.HIDDEN


def test_cards_independence(cards):
    """Verify that each card is an independent object."""
    ids = {id(card) for card in cards}
    assert len(ids) == len(cards)


@pytest.fixture
def count(cards):
    """Count the occurrences of each card value."""
    values = [card.value for card in cards]
    return Counter(values)


def test_cards_values(count):
    """Verify that all generated values are available."""
    for key in count.keys():
        assert key in Board.AVAILABLE_VALUES


def test_cards_repetition(count):
    """Verify that each selected value appears exactly twice."""
    for value in count.values():
        assert value == 2


def test_cards_different_values(count, cards):
    """Verify that the number of unique values matches the pair count."""
    assert len(count) == len(cards) // 2


@pytest.mark.parametrize("value", [100, -20])
def test_not_available_values(value):
    """Verify that unavailable sampled values raise an exception."""
    with patch('Core.board.random.sample') as mock_sampling:

        # Simulate an invalid value returned by sampling.
        mock_sampling.return_value = [1, value]

        with pytest.raises(
            ValueError,
            match="Value must be in the range of available values"
        ):
            Board(2, 2)


def test_sampling():
    """Verify that sampled values are used to generate matching pairs."""
    with patch('Core.board.random.sample') as mock_sampling:
        mock_sampling.return_value = [1, 3]
        board = Board(2, 2)

        cards = [
            board.get_card(row, col)
            for row in range(board.rows)
            for col in range(board.cols)
        ]

        values = [card.value for card in cards]
        count = Counter(values)

        for key in count.keys():
            assert key in [1, 3]

        for value in count.values():
            assert value == 2


def fake_shuffle(values):
    """Simulate a predictable in-place shuffle."""

    # Verify that pairs are created before shuffling.
    assert values == [1, 3, 1, 3]

    values[2], values[3] = values[3], values[2]


def test_shuffling():
    """Verify sampling, shuffling, and the final card arrangement."""
    with patch('Core.board.random.sample') as mock_sampling:
        with patch('Core.board.random.shuffle') as mock_shuffling:
            mock_sampling.return_value = [1, 3]

            # Replace random shuffling with a predictable operation.
            mock_shuffling.side_effect = fake_shuffle

            board = Board(2, 2)

            mock_sampling.assert_called_once_with(
                Board.AVAILABLE_VALUES, k=2
            )
            mock_shuffling.assert_called_once()

            cards = [
                board.get_card(row, col)
                for row in range(board.rows)
                for col in range(board.cols)
            ]

            values = [card.value for card in cards]
            assert values == [1, 3, 3, 1]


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
def test_get_card_invalid_inputs(
    row, col, expected_error, expected_message
):
    """Verify that invalid card positions are rejected."""
    board = Board(2, 3)

    with pytest.raises(expected_error, match=expected_message):
        board.get_card(row, col)


@pytest.mark.parametrize("row, col", [(0, 1), (1, 2), (0, 2)])
def test_get_card_valid_inputs(row, col):
    """Verify that valid positions return hidden Card objects."""
    board = Board(2, 3)
    card = board.get_card(row, col)

    assert type(card) == Card
    assert card.state == CardState.HIDDEN