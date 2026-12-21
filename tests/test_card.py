import pytest
from Core.card import CardState, Card


@pytest.fixture
def card():
    """Create a hidden card."""
    return Card('A')


@pytest.fixture
def revealed_card(card):
    """Create a revealed card."""
    card.reveal()
    return card


@pytest.fixture
def matched_card(revealed_card):
    """Create a matched card."""
    revealed_card.matched()
    return revealed_card


@pytest.mark.parametrize(
    "attribute, expected",
    [
        ('state', CardState.HIDDEN),
        ('value', 'A')
    ],
    ids=["Initial State", "Initial Value"]
)
def test_card(card, attribute, expected):
    """Verify the initial attributes of a new card."""
    result = getattr(card, attribute)
    assert result == expected


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('state', CardState.REVEALED),
        ('value', 'B')
    ],
    ids=["Modifying State", "Modifying Value"]
)
def test_changing_attribute_value(card, attribute, value):
    """Verify that the card attributes are read-only."""
    with pytest.raises(AttributeError):
        setattr(card, attribute, value)


@pytest.mark.parametrize(
    "fixture_card, final_state",
    [
        ('card', CardState.HIDDEN),
        ('revealed_card', CardState.HIDDEN),
        ('matched_card', CardState.MATCHED)
    ],
    ids=[
        "Hiding Hidden Card",
        "Hiding Revealed Card",
        "Hiding Matched Card"
    ]
)
def test_hide_card(request, fixture_card, final_state):
    """Test hiding a card from all possible states."""

    # Retrieve the fixture based on its parametrized name.
    card = request.getfixturevalue(fixture_card)

    card.hide()
    result = card.state

    assert result == final_state


@pytest.mark.parametrize(
    "fixture_card, final_state",
    [
        ('card', CardState.REVEALED),
        ('revealed_card', CardState.REVEALED),
        ('matched_card', CardState.MATCHED)
    ],
    ids=[
        "Revealing Hidden Card",
        "Revealing Revealed Card",
        "Revealing Matched Card"
    ]
)
def test_reveal_card(request, fixture_card, final_state):
    """Test revealing a card from all possible states."""
    card = request.getfixturevalue(fixture_card)

    card.reveal()
    result = card.state

    assert result == final_state


@pytest.mark.parametrize(
    "fixture_card, final_state",
    [
        ('card', CardState.HIDDEN),
        ('revealed_card', CardState.MATCHED),
        ('matched_card', CardState.MATCHED)
    ],
    ids=[
        "Matching Hidden Card",
        "Matching Revealed Card",
        "Matching Matched Card"
    ]
)
def test_match_card(request, fixture_card, final_state):
    """Test marking a card as matched from all possible states."""
    card = request.getfixturevalue(fixture_card)

    card.matched()
    result = card.state

    assert result == final_state