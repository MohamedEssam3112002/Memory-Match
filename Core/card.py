from enum import Enum, auto


class CardState(Enum):
    """Represents the possible states of a card."""

    HIDDEN = auto()
    REVEALED = auto()
    MATCHED = auto()


class Card:
    """Represents a single card and manages its state transitions."""

    def __init__(self, value):
        """Initialize a card with a given value."""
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
        """Reveal the card if it is hidden."""
        if self.__state == CardState.HIDDEN:
            self.__state = CardState.REVEALED

    def hide(self):
        """Hide the card if it is revealed."""
        if self.__state == CardState.REVEALED:
            self.__state = CardState.HIDDEN

    def matched(self):
        """Mark a revealed card as matched."""

        # The game is responsible for checking whether two cards match.
        if self.__state == CardState.REVEALED:
            self.__state = CardState.MATCHED