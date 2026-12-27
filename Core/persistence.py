import json
from .game import Difficulty


# Convert difficulty enum values into readable strings.
DIFFICULTY_PAIRS = {
    Difficulty.EASY: "Easy",
    Difficulty.MEDIUM: "Medium",
    Difficulty.HARD: "Hard"
}


def retrieve_data(filename='results.json'):
    """Load saved results from a JSON file."""
    try:
        with open(filename, 'r') as file:
            results = json.load(file)

    except FileNotFoundError:
        # Start with an empty list if no results file exists.
        results = []

    except json.JSONDecodeError:
        # Handle corrupted JSON files without crashing.
        print("Warning: Results file is corrupted.")
        results = []

    return results


def add_result(results, name, difficulty, attempts, elapsed_time, score):
    """Append a completed game's result to the results list."""
    result = {
        "Player Name": name,
        "Difficulty": DIFFICULTY_PAIRS[difficulty],
        "Attempts": attempts,
        "Elapsed Time": elapsed_time,
        "Score": score
    }

    results.append(result)


def write_data(results, filename='results.json'):
    """Save the results list to a JSON file."""
    with open(filename, 'w') as file:
        json.dump(results, file, indent=4)