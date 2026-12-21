from enum import Enum, auto

class CardState(Enum):
    HIDDEN = auto()
    REVEALED = auto()
    MATCHED = auto()

class Card:
    def __init__(self, value):
        self.__value = value
        self.__state = CardState.HIDDEN

    @property
    def value(self):
        return self.__value
    
    @property
    def state(self):
        return self.__state
    
    def reveal(self):
        if self.__state == CardState.HIDDEN:
            self.__state = CardState.REVEALED

    def hide(self):
        if self.__state == CardState.REVEALED:
            self.__state = CardState.HIDDEN
        
    def matched(self):
        if self.__state == CardState.REVEALED:
            self.__state = CardState.MATCHED