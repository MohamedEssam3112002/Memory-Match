import time
import os
from Core.game import Game, Difficulty, Result
from Core.card import CardState
from Core.scoring import scoring
from Core.validate_name import is_valid_name
from Core.persistence import retrieve_data, add_result, write_data
from Core.leaderboard import leaderboard


def clear_terminal():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def get_menu_choice(max_choice):
    """Prompt the player until a valid menu choice is entered."""
    while True:
        try:
            choice = int(input("Please enter your choice: "))
        except ValueError:
            print("The choice should be an integer.")
            continue

        if 0 <= choice <= max_choice:
            return choice

        print("Not a valid choice.")


def main_menu():
    """Display the main menu and return the player's choice."""
    print("Memory Match")
    print("\nMain Menu:")
    print("0 -> Start a new game.")
    print("1 -> View the leaderboard.")
    print("2 -> Exit.")

    return get_menu_choice(2)


def choosing_next_choice():
    """Display the available options after completing a game."""
    print("\n0 -> Restart.")
    print("1 -> Return to main menu.")
    print("2 -> Start another game.")
    print("3 -> Exit.")

    return get_menu_choice(3)


def choosing_difficulty():
    """Prompt the player to select a valid difficulty."""
    print("\nThe difficulty levels are:")
    print("0 -> Easy.")
    print("1 -> Medium.")
    print("2 -> Hard.")

    choice = get_menu_choice(2)

    return Difficulty(choice)


def choosing_leaderboard():
    """Select the difficulty of the leaderboard to display."""
    difficulty = choosing_difficulty()

    return difficulty.name.title()


def register():
    """Prompt the player until a valid name is entered."""
    print("Name rules:")
    print("- Between 2 and 30 characters.")
    print("- English letters and spaces only.")

    while True:
        name = input("Please enter your name: ")

        valid, name = is_valid_name(name)

        if valid:
            return name

        print("Not a valid name.")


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
        choosen_card = input(
            "\nEnter the row and column of card which you want to reveal: "
        )

        try:
            row, col = map(int, choosen_card.split())
        except ValueError:
            print("You should enter 2 integers.")
            continue

        try:
            state = game.select_card(row, col)
        except ValueError:
            print("Can not reveal this card.")
            continue
        except IndexError:
            print("This position is out of index.")
            continue

        # Refresh the board after a valid selection.
        clear_terminal()
        show_board(board)

        # Keep mismatched cards visible for one second before hiding them.
        if state == Result.MISMATCHED:
            time.sleep(1)
            game.hide_mismatched_cards()

            clear_terminal()
            show_board(board)

        # Display the current game statistics.
        score = scoring(game)
        print(f"\nNumber of attempts: {game.attempts}")
        print(f"Elapsed time: {game.elapsed_time:.2f}")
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


def start_game(name, difficulty, results):
    """Initialize, run, and save a completed game."""
    clear_terminal()

    game = Game(difficulty)
    board = game.board

    show_board(board)
    game_logic(game, board)

    # Calculate the final score and append the completed result.
    score = scoring(game)

    add_result(
        results, name, game.difficulty,
        game.attempts, game.elapsed_time, score
    )

    # Save the result immediately after completing the game.
    write_data(results)

    # Display the final game statistics.
    clear_terminal()

    print("Game is finished")
    print(f"Name: {name}")
    print(f"Number of attempts: {game.attempts}")
    print(f"Total time: {game.elapsed_time:.2f}")
    print(f"Score: {score}")


def run_menu(results):
    """Handle navigation between games and menus."""
    while True:
        clear_terminal()
        choice = main_menu()

        match choice:
            case 0:
                clear_terminal()

                name = register()

                clear_terminal()
                print(f"Welcome {name}")

                difficulty = choosing_difficulty()
                start_game(name, difficulty, results)

                while True:
                    next_choice = choosing_next_choice()

                    match next_choice:
                        case 0:
                            # Restart with the same player and difficulty.
                            start_game(name, difficulty, results)

                        case 1:
                            # Return to the main menu.
                            break

                        case 2:
                            # Start a game with a new difficulty.
                            clear_terminal()
                            difficulty = choosing_difficulty()
                            start_game(name, difficulty, results)

                        case 3:
                            return

            case 1:
                clear_terminal()

                difficulty = choosing_leaderboard()
                filtered_result = leaderboard(results, difficulty)

                clear_terminal()
                show_leaderboard(filtered_result, difficulty)

                # Wait until the player returns to the main menu.
                while True:
                    back = input("\nEnter q to return to the main menu: ")

                    if back.strip().lower() == 'q':
                        break

            case 2:
                return


def main():
    """Load saved results, run the application, and handle exit."""
    results = retrieve_data()

    try:
        run_menu(results)

    except KeyboardInterrupt:
        print("\nGame interrupted.")

    # Preserve completed game results before exiting.
    write_data(results)

    print("Thanks for playing!")


if __name__ == "__main__":
    main()