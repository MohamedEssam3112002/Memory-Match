import re


PATTERN = re.compile(r'[A-Za-z]+(?: [A-Za-z]+)*')


def is_valid_name(name):
    """Normalize a player name and return its validity and cleaned value."""

    # Remove unnecessary whitespace from the name.
    name = name.strip()
    name = re.sub(r'\s+', ' ', name)

    if 2 <= len(name) <= 30:
        return bool(PATTERN.fullmatch(name)), name

    return False, name