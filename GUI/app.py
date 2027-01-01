"""Manage the graphical application and navigation between screens."""

import tkinter as tk
from tkinter import messagebox

from Core.game import Game
from Core.persistence import retrieve_data, add_result, write_data
from Core.scoring import scoring
from Core.leaderboard import leaderboard

from .main_menu import MainMenuFrame
from .game_setup import GameSetupFrame
from .game_screen import GameFrame
from .game_over import GameOverFrame
from .leaderboard_difficulty import LeaderboardDifficultyFrame
from .leaderboard import LeaderboardFrame
from .sound import stop_sound


class MemoryMatchApp:
    """Manage application screens, game sessions, and saved results."""

    def __init__(self, root):
        """Initialize the application and its screens."""
        self.root = root
        self.root.title("Memory Match")
        self.root.geometry("1000x700+100+50")
        self.root.resizable(False, False)
        self.root.configure(bg="#0F172A")
        self.root.protocol("WM_DELETE_WINDOW", self.confirm_exit)

        # Initialize the current game and load saved results.
        self.game = None
        self.player_name = None
        self.results = retrieve_data()

        # Create a shared container for all application screens.
        self.container = tk.Frame(self.root, bg="#0F172A")
        self.container.pack(fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {
            "MainMenu": MainMenuFrame(self.container, self),
            "GameSetup": GameSetupFrame(self.container, self),
            "Game": GameFrame(self.container, self),
            "GameOver": GameOverFrame(self.container, self),
            "LeaderboardDifficulty": LeaderboardDifficultyFrame(
                self.container, self
            ),
            "Leaderboard": LeaderboardFrame(self.container, self)
        }

        # Stack all screens in the same grid cell.
        for frame in self.frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("MainMenu")

    def show_frame(self, name):
        """Display the requested application screen."""

        # Preserve the victory sound on the game completion screen.
        if name != "GameOver":
            stop_sound()

        self.frames[name].tkraise()

    def confirm_exit(self):
        """Confirm application exit and preserve saved results."""
        answer = messagebox.askyesno(
            title="Exit Game",
            message="Are you sure you want to exit?",
            parent=self.root
        )

        if answer:
            write_data(self.results)
            stop_sound()
            self.root.destroy()

    def start_game(self, name, difficulty):
        """Create a new game and display its board."""
        self.game = Game(difficulty)
        self.player_name = name

        self.frames["Game"].load_game(name, self.game)
        self.show_frame("Game")

    def show_game_over(self, name, game):
        """Save the completed game result and display its statistics."""
        score = scoring(game)

        add_result(
            self.results, name, game.difficulty,
            game.attempts, game.elapsed_time, score
        )

        # Persist the result immediately after completing the game.
        write_data(self.results)

        self.frames["GameOver"].load_result(name, game)
        self.show_frame("GameOver")

    def show_leaderboard(self, difficulty):
        """Display ranked results for the selected difficulty."""
        filtered_results = leaderboard(self.results, difficulty)

        self.frames["Leaderboard"].load_leaderboard(
            difficulty, filtered_results
        )
        self.show_frame("Leaderboard")

    def run(self):
        """Start the Tkinter event loop."""
        self.root.mainloop()