"""Provide the player registration and difficulty selection screen."""

import tkinter as tk
from tkinter import messagebox

from Core.validate_name import is_valid_name
from Core.game import Difficulty


class GameSetupFrame(tk.Frame):
    """Collect player information and configure a new game."""

    def __init__(self, parent, app):
        """Initialize the game setup form and navigation buttons."""
        super().__init__(parent, bg="#0F172A")
        self.app = app

        setup = tk.Frame(self, bg="#0F172A")
        setup.pack(expand=True, padx=20, pady=10)

        tk.Label(setup, text="Game Setup", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 30, "bold")
                 ).grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Player name input.
        tk.Label(setup, text="Player Name", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 13, "bold")
                 ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.player_name = tk.StringVar()

        entry = tk.Entry(setup, textvariable=self.player_name,
                         bg="#1E293B", fg="#F8FAFC",
                         insertbackground="#F8FAFC",
                         font=("Segoe UI", 13), width=22, relief="flat")
        entry.grid(row=1, column=1, padx=10, pady=8, ipady=6, sticky="ew")

        tk.Label(setup, text="English letters and spaces, 2–30 characters.",
                 bg="#0F172A", fg="#94A3B8", font=("Segoe UI", 10)
                 ).grid(row=2, column=0, columnspan=2, pady=(0, 12))

        # Difficulty selection.
        tk.Label(setup, text="Difficulty", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 13, "bold")
                 ).grid(row=3, column=0, padx=10, sticky="nw")

        difficulty = tk.Frame(setup, bg="#0F172A")
        difficulty.grid(row=3, column=1, padx=10, sticky="w")

        self.difficulty = tk.IntVar(value=Difficulty.EASY.value)

        levels = [
            (Difficulty.EASY, "Easy (3 × 4)"),
            (Difficulty.MEDIUM, "Medium (4 × 4)"),
            (Difficulty.HARD, "Hard (4 × 6)")
        ]

        for level, label in levels:
            tk.Radiobutton(
                difficulty, text=label, variable=self.difficulty,
                value=level.value, bg="#0F172A", fg="#F8FAFC",
                selectcolor="#1E293B", activebackground="#0F172A",
                activeforeground="#F8FAFC", font=("Segoe UI", 12)
            ).pack(anchor="w", pady=4)

        # Navigation buttons.
        tk.Button(setup, text="Start Game", bg="#6366F1",
                  fg="#F8FAFC", font=("Segoe UI", 13, "bold"),
                  height=2, command=self.submit, relief="flat"
                  ).grid(row=4, column=0, columnspan=2,
                         pady=(20, 8), sticky="ew")

        tk.Button(setup, text="Back", bg="#334155",
                  fg="#F8FAFC", font=("Segoe UI", 13, "bold"),
                  height=2, relief="flat",
                  command=lambda: self.app.show_frame("MainMenu")
                  ).grid(row=5, column=0, columnspan=2, sticky="ew")

    def submit(self):
        """Validate the player name and start the selected game."""
        name = self.player_name.get()
        valid, name = is_valid_name(name)

        if not valid:
            messagebox.showerror(
                title="Invalid Name",
                message="Use English letters and spaces, "
                        "between 2 and 30 characters.",
                parent=self
            )
            return

        difficulty = Difficulty(self.difficulty.get())
        self.app.start_game(name, difficulty)