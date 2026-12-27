import time
import os
from Core.game import Game, Difficulty, Result
from Core.card import CardState
from Core.scoring import scoring
from Core.validate_name import is_valid_name
from Core.persistence import retrieve_data, add_result, write_data
from Core.leaderboard import leaderboard


def register():
    """Prompt the player until a valid name is entered."""
    while True:
        try:
            name = input("Please enter your name: ")
        except KeyboardInterrupt:
            quit()

        valid, name = is_valid_name(name)

        if valid:
            return name

        print("Not a valid name.")


def choosing_difficulty():
    """Prompt the player to select a valid difficulty."""
    while True:
        print(
            "The difficulty levels are:\n"
            "    0 -> Easy\n"
            "    1 -> Medium\n"
            "    2 -> Hard"
        )

        try:
            choice = input("Please enter the difficulty: ")
        except KeyboardInterrupt:
            quit()

        try:
            choice = int(choice)
        except ValueError:
            print("The choice should be an integer.")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        try:
            difficulty = Difficulty(int(choice))
        except ValueError:
            print(f"{choice} is not a valid choice")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        game = Game(difficulty)
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        break

    return game


def show_board(board):
    """Display the current board in the terminal."""
    for i in range(board.rows):
        for j in range(board.cols):
            card = board.get_card(i, j)

            # Display a placeholder instead of a hidden card's value.
            value = '-' if card.state == CardState.HIDDEN else card.value
            print(value, end='\t')

        print()


def game_logic(game, board):
    """Handle player input and run the terminal game loop."""
    while not game.is_finished:
        try:
            choosen_card = input(
                "Enter the row and column of card which you want to reveal: "
            )
        except KeyboardInterrupt:
            quit()

        try:
            row, col = map(int, choosen_card.split())
        except TypeError:
            print("The row and column values should be integers.")
            time.sleep(1)
            continue
        except ValueError:
            print("You should enter 2 numbers.")
            time.sleep(1)
            continue

        try:
            state = game.select_card(row, col)
        except ValueError:
            print("Can not reveal this card.")
            time.sleep(1)
            continue
        except IndexError:
            print("This position is out of index.")
            time.sleep(1)
            continue

        show_board(board)

        # Keep mismatched cards visible for one second before hiding them.
        if state == Result.MISMATCHED:
            time.sleep(1)
            game.hide_mismatched_cards()
            os.system('cls' if os.name == 'nt' else 'clear')
            show_board(board)

        # Display the current game statistics.
        score = scoring(game)
        print(f"Number of attempts: {game.attempts}")
        print(f"Elapsed time: {game.elapsed_time}")
        print(f"Matched pairs: {game.matched_pairs}")
        print(f"Remaining pairs: {game.remaining_pairs}")
        print(f"Score: {score}")


def show_leaderboard(filtered_result, difficulty):
    """Display ranked results for a difficulty level."""

    # Display the leaderboard title and column headers.
    print(f"\n{difficulty} Leaderboard")
    print("-" * 68)

    print(
        f"{'Player Name':<30} "
        f"{'Attempts':^10} "
        f"{'Elapsed Time':^15} "
        f"{'Score':>10}"
    )

    print("-" * 68)

    # Display each result using fixed-width columns.
    for result in filtered_result:
        print(
            f"{result['Player Name']:<30} "
            f"{result['Attempts']:^10} "
            f"{result['Elapsed Time']:^15.2f} "
            f"{result['Score']:>10}"
        )

    print("-" * 68)


# Load previously saved game results.
os.system('cls' if os.name == 'nt' else 'clear')
results = retrieve_data()

# Register the player.
print("Name rules:")
print("- Between 2 and 30 characters.")
print("- English letters and spaces only.")
name = register()
print(f"Welcome {name}")

time.sleep(1)
os.system('cls' if os.name == 'nt' else 'clear')

# Initialize and run a new game.
game = choosing_difficulty()
board = game.board
show_board(board)
game_logic(game, board)

# Calculate the final score and append the completed game's result.
score = scoring(game)
add_result(
    results, name, game.difficulty,
    game.attempts, game.elapsed_time, score
)

time.sleep(1)

# Display the final game results.
os.system('cls' if os.name == 'nt' else 'clear')
print("Game is finished")
print(f"Name: {name}")
print(f"Number of attempts: {game.attempts}")
print(f"Total time: {game.elapsed_time}")
print(f"Score: {score}")

# Display the leaderboard for the completed game's difficulty.
difficulty = game.difficulty.name.title()
filtered_result = leaderboard(results, difficulty)
show_leaderboard(filtered_result, difficulty)

# Save both previous and newly added game results.
write_data(results)