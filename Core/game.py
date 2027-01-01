import time
from enum import Enum, auto
from .card import CardState
from .board import Board


class Difficulty(Enum):
    """Represents the available game difficulty levels."""

    EASY = 0
    MEDIUM = 1
    HARD = 2


class Result(Enum):
    """Represents the possible results of selecting a card."""

    REVEALED = auto()
    MATCHED = auto()
    MISMATCHED = auto()


class Game:
    """Manages game rules, card selections, statistics, and timing."""

    def __init__(self, difficulty):
        """Initialize a new game based on the selected difficulty."""
        if difficulty == Difficulty.EASY:
            rows = 3
            cols = 4
        elif difficulty == Difficulty.MEDIUM:
            rows = 4
            cols = 4
        elif difficulty == Difficulty.HARD:
            rows = 4
            cols = 6
        else:
            raise ValueError("Not valid difficulty")

        self.__board = Board(rows, cols)
        self.__attempts = 0
        self.__start_time = None
        self.__end_time = None
        self.__revealed_cards = []
        self.__matched_cards = 0
        self.__is_finished = False
        self.__difficulty = difficulty
        self.__clicks = {}

    @property
    def attempts(self):
        """Return the number of completed attempts."""
        return self.__attempts

    @property
    def matched_pairs(self):
        """Return the number of matched pairs."""
        return self.__matched_cards // 2

    @property
    def remaining_pairs(self):
        """Return the number of unmatched pairs."""
        total_pairs = self.__board.rows * self.__board.cols // 2
        return total_pairs - self.matched_pairs

    @property
    def is_finished(self):
        """Return whether all card pairs have been matched."""
        return self.__is_finished

    @property
    def difficulty(self):
        """Return the selected difficulty level."""
        return self.__difficulty

    @property
    def board(self):
        """Return the current game board."""
        return self.__board

    @property
    def elapsed_time(self):
        """Return the elapsed game time in seconds."""
        if self.__start_time is None:
            return 0

        # Preserve the final elapsed time after game completion.
        if self.__is_finished:
            return self.__end_time - self.__start_time

        return time.monotonic() - self.__start_time
    
    @property
    def repeated_clicks(self):
        """Return the number of repeated card selections in mismatched pairs."""
        return sum(count - 1 for count in self.__clicks.values())

    def select_card(self, row, col):
        """Process a card selection and return its result."""
        if self.__is_finished:
            return

        # Block further selections while a mismatched pair is visible.
        if len(self.__revealed_cards) >= 2:
            raise ValueError("Can not reveal more than 2 cards")

        card = self.__board.get_card(row, col)

        # Start the timer on the first card selection.
        if self.__start_time is None:
            self.__start_time = time.monotonic()

        if card.state == CardState.HIDDEN:
            card.reveal()
            self.__revealed_cards.append(card)

        elif card.state == CardState.REVEALED:
            raise ValueError("Can not select the same card twice")

        elif card.state == CardState.MATCHED:
            raise ValueError("This card is already matched")

        # An attempt is counted after selecting two valid cards.
        if len(self.__revealed_cards) == 2:
            self.__attempts += 1
            return self._check_matching()

        return Result.REVEALED

    def _check_matching(self):
        """Compare the two revealed cards and update the game state."""
        card1 = self.__revealed_cards[0]
        card2 = self.__revealed_cards[1]

        if card1.value == card2.value:
            card1.matched()
            card2.matched()

            self.__matched_cards += 2
            self.__revealed_cards.clear()

            # Finish the game when all cards have been matched.
            if self.__matched_cards >= self.__board.rows * self.__board.cols:
                self.__is_finished = True
                self.__end_time = time.monotonic()

            return Result.MATCHED
        
        self.__clicks[card1] = self.__clicks.get(card1, 0) + 1
        self.__clicks[card2] = self.__clicks.get(card2, 0) + 1
        # Keep mismatched cards visible until the interface hides them.
        return Result.MISMATCHED

    def hide_mismatched_cards(self):
        """Hide the pending mismatched pair and allow new selections."""
        if len(self.__revealed_cards) == 2:
            for card in self.__revealed_cards:
                card.hide()

            self.__revealed_cards.clear()