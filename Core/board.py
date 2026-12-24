import random
from .card import Card
from .constants import CARD_VALUES


class Board:
    """Manages card generation, arrangement, and access."""

    AVAILABLE_VALUES = CARD_VALUES

    def __init__(self, rows, cols):
        """Initialize a board with valid dimensions."""
        if type(rows) is not int or type(cols) is not int:
            raise TypeError("Rows and columns must be integers")

        if (rows <= 0) or (cols <= 0):
            raise ValueError("Rows and columns must be positive")

        if (rows * cols) % 2 != 0:
            raise ValueError("Total number of cards must be even")

        if rows * cols // 2 > len(Board.AVAILABLE_VALUES):
            raise ValueError("Not enough available values")

        self.__rows = rows
        self.__cols = cols

        # Initialize an empty grid before generating cards.
        self.__cards = [[None] * cols for _ in range(rows)]
        self._generate_cards()

    @property
    def rows(self):
        """Return the number of rows."""
        return self.__rows

    @property
    def cols(self):
        """Return the number of columns."""
        return self.__cols

    def _generate_cards(self):
        """Generate matching pairs and distribute them randomly."""
        number_of_pairs = self.__rows * self.__cols // 2

        # Select unique values and duplicate them to create pairs.
        selected_values = random.sample(
            Board.AVAILABLE_VALUES, k=number_of_pairs
        )
        values = selected_values * 2
        random.shuffle(values)

        # Create independent Card objects and fill the grid.
        k = 0
        for i in range(self.__rows):
            for j in range(self.__cols):
                self.__cards[i][j] = Card(values[k])
                k += 1

    def get_card(self, row, col):
        """Return the card at a valid board position."""
        if type(row) is not int or type(col) is not int:
            raise TypeError("Rows and columns must be integers")

        if not (0 <= row < self.__rows and 0 <= col < self.__cols):
            raise IndexError("Card position out of range")

        return self.__cards[row][col]