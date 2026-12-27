import pytest
from Core.validate_name import is_valid_name

@pytest.mark.parametrize(
    "name, expected_valid, expected_name",
    [
        ("Mohamed", True, "Mohamed"),
        ("Mohamed Ali", True, "Mohamed Ali"),
        ("  Mohamed  ", True, "Mohamed"),
        ("Mohamed   Ali", True, "Mohamed Ali"),
        ("Mohamed\tAli", True, "Mohamed Ali"),
        ("Al", True, "Al"),
        ("A" * 30, True, "A" * 30),
        ("A" * 31, False, "A" * 31),
        ("M", False, "M"),
        ("", False, ""),
        ("   ", False, ""),
        ("Mohamed123", False, "Mohamed123"),
        ("Mohamed_Ali", False, "Mohamed_Ali"),
        ("Ahmed@", False, "Ahmed@"),
        ("محمد", False, "محمد")
    ],
    ids=[
        "Single Name",
        "Full Name",
        "Leading and Trailing Spaces",
        "Multiple Spaces",
        "Tab Character",
        "Minimum Length",
        "Maximum Length",
        "Exceeds Maximum Length",
        "Below Minimum Length",
        "Empty Name",
        "Whitespace Only",
        "Contains Numbers",
        "Contains Underscore",
        "Contains Special Characters",
        "Non English Name"
    ]
)
def test_name_validation(name, expected_valid, expected_name):
    """Verify player name validation and whitespace normalization."""
    valid, new_name = is_valid_name(name)

    assert valid == expected_valid
    assert new_name == expected_name