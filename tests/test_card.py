import pytest
from Core.card import CardState, Card


@pytest.fixture
def card():
    """Create a hidden card."""
    return Card(2)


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
        ('value', 2)
    ],
    ids=["Initial State", "Initial Value"]
)
def test_valid_card(card, attribute, expected):
    """Verify the initial attributes of a valid card."""
    result = getattr(card, attribute)
    assert result == expected


@pytest.mark.parametrize(
    "value, expected_error, expected_message",
    [
        (100, ValueError, "Value must be in the range of available values"),
        (-20, ValueError, "Value must be in the range of available values"),
        (True, TypeError, "Value must be an integer"),
        (3.0, TypeError, "Value must be an integer")
    ],
    ids=[
        "Large Positive Integer",
        "Negative Integer",
        "Boolean Value",
        "Float Number"
    ]
)
def test_invalid_card(value, expected_error, expected_message):
    """Verify that invalid card values and types are rejected."""
    with pytest.raises(expected_error, match=expected_message):
        Card(value)


@pytest.mark.parametrize(
    "attribute, value",
    [
        ('state', CardState.REVEALED),
        ('value', 6)
    ],
    ids=["Modifying State", "Modifying Value"]
)
def test_changing_attribute_value(card, attribute, value):
    """Verify that the card attributes are read-only."""
    with pytest.raises(AttributeError):
        setattr(card, attribute, value)


def test_valid_hide_card(revealed_card):
    """Verify that a revealed card can be hidden."""
    revealed_card.hide()
    result = revealed_card.state
    expected = CardState.HIDDEN

    assert result == expected


@pytest.mark.parametrize(
    "fixture_card, expected_error, expected_message",
    [
        ('card', ValueError, "This card is already hidden"),
        ('matched_card', ValueError, "Can not hide matched card")
    ],
    ids=[
        "Hiding Hidden Card",
        "Hiding Matched Card"
    ]
)
def test_invalid_hide_card(
    request, fixture_card, expected_error, expected_message
):
    """Verify that invalid hide operations raise an exception."""

    # Retrieve the prepared card using its fixture name.
    card = request.getfixturevalue(fixture_card)

    with pytest.raises(expected_error, match=expected_message):
        card.hide()


def test_valid_reveal_card(card):
    """Verify that a hidden card can be revealed."""
    card.reveal()
    result = card.state
    expected = CardState.REVEALED

    assert result == expected


@pytest.mark.parametrize(
    "fixture_card, expected_error, expected_message",
    [
        ('revealed_card', ValueError, "This card is already revealed"),
        ('matched_card', ValueError, "Can not reveal matched card")
    ],
    ids=[
        "Revealing Revealed Card",
        "Revealing Matched Card"
    ]
)
def test_invalid_reveal_card(
    request, fixture_card, expected_error, expected_message
):
    """Verify that invalid reveal operations raise an exception."""
    card = request.getfixturevalue(fixture_card)

    with pytest.raises(expected_error, match=expected_message):
        card.reveal()


def test_valid_match_card(revealed_card):
    """Verify that a revealed card can be marked as matched."""
    revealed_card.matched()
    result = revealed_card.state
    expected = CardState.MATCHED

    assert result == expected


@pytest.mark.parametrize(
    "fixture_card, expected_error, expected_message",
    [
        ('card', ValueError, "Can not match hidden card"),
        ('matched_card', ValueError, "This card is already matched")
    ],
    ids=[
        "Matching Hidden Card",
        "Matching Matched Card"
    ]
)
def test_invalid_match_card(
    request, fixture_card, expected_error, expected_message
):
    """Verify that invalid match operations raise an exception."""
    card = request.getfixturevalue(fixture_card)

    with pytest.raises(expected_error, match=expected_message):
        card.matched()