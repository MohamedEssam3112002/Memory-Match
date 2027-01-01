"""Display the completed game's results and navigation options."""

import tkinter as tk

from Core.scoring import scoring


class GameOverFrame(tk.Frame):
    """Represent the game completion screen."""

    def __init__(self, parent, app):
        """Initialize the result display and navigation buttons."""
        super().__init__(parent, bg="#0F172A")
        self.app = app
        self.game = None
        self.player_name = None

        # Center the game completion content.
        content = tk.Frame(self, bg="#0F172A")
        content.pack(expand=True)

        tk.Label(content, text="Congratulations!",
                 bg="#0F172A", fg="#FACC15",
                 font=("Segoe UI", 30, "bold")
                 ).pack(pady=10)

        # Display the completed game's statistics.
        self.stats_label = tk.Label(
            content, bg="#0F172A", fg="#F8FAFC",
            font=("Segoe UI", 16)
        )
        self.stats_label.pack(pady=15)

        # Post-game navigation options.
        tk.Button(content, text="Restart", bg="#6366F1",
                  fg="#F8FAFC", width=20, height=2,
                  font=("Segoe UI", 13), relief="flat",
                  command=self.restart_game
                  ).pack(pady=5)

        tk.Button(content, text="Start Another Game", bg="#6366F1",
                  fg="#F8FAFC", width=20, height=2,
                  font=("Segoe UI", 13), relief="flat",
                  command=lambda: self.app.show_frame("GameSetup")
                  ).pack(pady=5)

        tk.Button(content, text="Main Menu", bg="#334155",
                  fg="#F8FAFC", width=20, height=2,
                  font=("Segoe UI", 13), relief="flat",
                  command=lambda: self.app.show_frame("MainMenu")
                  ).pack(pady=5)

        tk.Button(content, text="Exit", bg="#991B1B",
                  fg="#F8FAFC", width=20, height=2,
                  font=("Segoe UI", 13), relief="flat",
                  command=self.app.confirm_exit
                  ).pack(pady=5)

    def load_result(self, name, game):
        """Load and display the completed game's final statistics."""
        self.player_name = name
        self.game = game

        self.stats_label.configure(
            text=f"Player: {name}\n"
                 f"Difficulty: {game.difficulty.name.title()}\n"
                 f"Attempts: {game.attempts}\n"
                 f"Time: {game.elapsed_time:.2f} seconds\n"
                 f"Score: {scoring(game)}"
        )

    def restart_game(self):
        """Start a new game with the same player and difficulty."""
        self.app.start_game(self.player_name, self.game.difficulty)