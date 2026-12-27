import pytest
import json
from Core.persistence import retrieve_data, add_result, write_data
from Core.game import Difficulty


@pytest.fixture
def test_file(tmp_path):
    """Provide a temporary file path for each test."""
    file_path = tmp_path / "test.json"

    assert not file_path.exists()
    return file_path


def test_reading_from_missing_file(test_file):
    """Verify that a missing file returns an empty list."""
    results = retrieve_data(test_file)

    assert results == []


@pytest.mark.parametrize(
    "content",
    [
        "",
        "Invalid JSON",
        '{"Score": 100',
        '[1, 2, 3,]'
    ]
)
def test_reading_from_corrupted_json_file(test_file, content):
    """Verify that corrupted JSON files are handled correctly."""
    test_file.write_text(content)

    results = retrieve_data(test_file)

    assert results == []


def test_right_valid_data(test_file):
    """Verify that valid JSON data is retrieved correctly."""
    data = [{2: 4}, {3: 6}]

    with open(test_file, 'w') as file:
        json.dump(data, file)

    results = retrieve_data(test_file)

    # JSON converts integer dictionary keys into strings.
    assert results == [{'2': 4}, {'3': 6}]


def test_reading_from_empty_results(test_file):
    """Verify that a JSON file containing an empty list is loaded correctly."""
    data = []

    with open(test_file, 'w') as file:
        json.dump(data, file)

    results = retrieve_data(test_file)

    assert results == []


@pytest.mark.parametrize(
    "name, difficulty, attempts, elapsed_time, score, expected_difficulty",
    [
        ("Mohamed", Difficulty.EASY, 12, 10, 200, "Easy"),
        ("Ali", Difficulty.MEDIUM, 20, 30, 230, "Medium"),
        ("Mahmoud", Difficulty.HARD, 30, 90, 370, "Hard"),
    ],
    ids=["Easy Game", "Medium Game", "Hard Game"]
)
def test_add_result(
    test_file, name, difficulty, attempts,
    elapsed_time, score, expected_difficulty
):
    """Verify that new results are appended without removing existing data."""
    results = retrieve_data(test_file)

    assert results == []

    # Add existing data to verify that it is preserved.
    results.append(5)

    add_result(results, name, difficulty, attempts, elapsed_time, score)

    assert results == [
        5,
        {
            "Player Name": name,
            "Difficulty": expected_difficulty,
            "Attempts": attempts,
            "Elapsed Time": elapsed_time,
            "Score": score
        }
    ]


def test_writing_data(test_file):
    """Verify that data is written correctly to a JSON file."""
    data = [{2: 4}, {3: 6}]

    write_data(data, test_file)

    with open(test_file, 'r') as file:
        retrieved_data = json.load(file)

    assert retrieved_data == [{'2': 4}, {'3': 6}]


def test_retrieving_data(test_file):
    """Verify that game results can be saved and retrieved correctly."""
    results = retrieve_data(test_file)

    assert results == []

    add_result(results, "Mohamed", Difficulty.EASY, 10, 30, 100)

    assert results == [
        {
            "Player Name": "Mohamed",
            "Difficulty": "Easy",
            "Attempts": 10,
            "Elapsed Time": 30,
            "Score": 100
        }
    ]

    # Save the results and load them again.
    write_data(results, test_file)
    results = retrieve_data(test_file)

    assert results == [
        {
            "Player Name": "Mohamed",
            "Difficulty": "Easy",
            "Attempts": 10,
            "Elapsed Time": 30,
            "Score": 100
        }
    ]