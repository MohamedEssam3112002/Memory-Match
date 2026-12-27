import pytest
from Core.leaderboard import leaderboard


def make_result(name, difficulty, score, elapsed_time, attempts):
    """Create sample game result data."""
    return {
        "Player Name": name,
        "Difficulty": difficulty,
        "Score": score,
        "Elapsed Time": elapsed_time,
        "Attempts": attempts
    }


@pytest.mark.parametrize(
    'difficulty', ['Easy', 'Medium', 'Hard']
)
def test_empty_leaderboard(difficulty):
    """Verify that empty results return an empty leaderboard."""
    results = []
    filtered_result = leaderboard(results, difficulty)

    assert filtered_result == []


@pytest.mark.parametrize(
    'difficulty, length',
    [('Easy', 2), ('Medium', 1), ('Hard', 1)]
)
def test_filtering_difficulty(difficulty, length):
    """Verify that results are filtered by difficulty."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 8),
        make_result("Ahmed", "Hard", 900, 40, 15),
        make_result("Ali", "Medium", 600, 50, 10),
        make_result("Omar", "Easy", 400, 20, 7)
    ]

    filtered_result = leaderboard(results, difficulty)

    for result in filtered_result:
        assert result['Difficulty'] == difficulty

    assert len(filtered_result) == length


def test_no_match():
    """Verify that a difficulty with no saved results returns an empty list."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 8),
        make_result("Ahmed", "Medium", 600, 40, 10)
    ]

    filtered_result = leaderboard(results, 'Hard')

    assert filtered_result == []


def test_sorting_by_score():
    """Verify that higher scores are ranked first."""
    results = [
        make_result("Mohamed", "Easy", 200, 20, 7),
        make_result("Ahmed", "Easy", 500, 40, 9),
        make_result("Ali", "Easy", 300, 30, 8)
    ]

    filtered_result = leaderboard(results, "Easy")
    names = [result['Player Name'] for result in filtered_result]

    assert names == ['Ahmed', 'Ali', 'Mohamed']


def test_sorting_by_time():
    """Verify that shorter times break score ties."""
    results = [
        make_result("Mohamed", "Easy", 300, 50, 7),
        make_result("Ahmed", "Easy", 300, 20, 10),
        make_result("Ali", "Easy", 300, 30, 8)
    ]

    filtered_result = leaderboard(results, "Easy")
    names = [result['Player Name'] for result in filtered_result]

    assert names == ['Ahmed', 'Ali', 'Mohamed']


def test_sorting_by_attempts():
    """Verify that fewer attempts break score and time ties."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 12),
        make_result("Ahmed", "Easy", 300, 30, 8),
        make_result("Ali", "Easy", 300, 30, 10)
    ]

    filtered_result = leaderboard(results, "Easy")
    names = [result['Player Name'] for result in filtered_result]

    assert names == ['Ahmed', 'Ali', 'Mohamed']


def test_sorting_by_equality():
    """Verify that equal results preserve their original order."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 8),
        make_result("Ahmed", "Easy", 300, 30, 8),
        make_result("Ali", "Easy", 300, 30, 8)
    ]

    filtered_result = leaderboard(results, "Easy")
    names = [result['Player Name'] for result in filtered_result]

    assert names == ['Mohamed', 'Ahmed', 'Ali']


def test_combined_sorting():
    """Verify that all ranking rules work together."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 8),
        make_result("Ahmed", "Easy", 500, 40, 10),
        make_result("Ali", "Easy", 500, 20, 9),
        make_result("Omar", "Easy", 500, 20, 7),
        make_result("Mahmoud", "Easy", 400, 15, 6)
    ]

    filtered_result = leaderboard(results, "Easy")
    names = [result['Player Name'] for result in filtered_result]

    assert names == ["Omar", "Ali", "Ahmed", "Mahmoud", "Mohamed"]


def test_keeping_original_result():
    """Verify that sorting does not change the original results order."""
    results = [
        make_result("Mohamed", "Easy", 300, 30, 8),
        make_result("Ahmed", "Easy", 500, 40, 10),
        make_result("Ali", "Easy", 500, 20, 9),
        make_result("Omar", "Easy", 500, 20, 7),
        make_result("Mahmoud", "Easy", 400, 15, 6)
    ]

    leaderboard(results, "Easy")

    # Check the original results instead of the sorted results.
    names = [result['Player Name'] for result in results]

    assert names == ["Mohamed", "Ahmed", "Ali", "Omar", "Mahmoud"]