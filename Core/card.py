from enum import Enum, auto
from .constants import CARD_VALUES


class CardState(Enum):
    """Represents the possible states of a card."""

    HIDDEN = auto()
    REVEALED = auto()
    MATCHED = auto()


class Card:
    """Represents a single card and manages its state transitions."""

    def __init__(self, value):
        """Initialize a hidden card with a valid integer value."""
        if type(value) is not int:
            raise TypeError("Value must be an integer")

        if value not in CARD_VALUES:
            raise ValueError("Value must be in the range of available values")

        self.__value = value

        # All cards start hidden.
        self.__state = CardState.HIDDEN
        
    @property
    def value(self):
        """Return the card's fixed value."""
        return self.__value

    @property
    def state(self):
        """Return the current state of the card."""
        return self.__state

    def reveal(self):
        """Reveal a hidden card or raise ValueError."""
        if self.__state == CardState.MATCHED:
            raise ValueError("Can not reveal matched card")
        elif self.__state == CardState.REVEALED:
            raise ValueError("This card is already revealed")

        self.__state = CardState.REVEALED

    def hide(self):
        """Hide a revealed card or raise ValueError."""
        if self.__state == CardState.MATCHED:
            raise ValueError("Can not hide matched card")
        elif self.__state == CardState.HIDDEN:
            raise ValueError("This card is already hidden")

        self.__state = CardState.HIDDEN

    def matched(self):
        """Mark a revealed card as matched or raise ValueError."""
        if self.__state == CardState.HIDDEN:
            raise ValueError("Can not match hidden card")
        elif self.__state == CardState.MATCHED:
            raise ValueError("This card is already matched")

        # The game is responsible for comparing card values.
        self.__state = CardState.MATCHED