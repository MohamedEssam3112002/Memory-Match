"""Provide difficulty selection for viewing the leaderboard."""

import tkinter as tk


class LeaderboardDifficultyFrame(tk.Frame):
    """Represent the leaderboard difficulty selection screen."""

    def __init__(self, parent, app):
        """Initialize the difficulty options and navigation buttons."""
        super().__init__(parent, bg="#0F172A")
        self.app = app

        # Center the menu content within the screen.
        menu = tk.Frame(self, bg="#0F172A")
        menu.pack(expand=True)

        tk.Label(menu, text="Leaderboard", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 32, "bold")
                 ).pack(pady=(0, 25))

        tk.Label(menu, text="Choose Difficulty", bg="#0F172A",
                 fg="#94A3B8", font=("Segoe UI", 16, "bold")
                 ).pack(pady=(0, 15))

        # Allow the player to select one difficulty level.
        difficulty = tk.Frame(menu, bg="#0F172A")
        difficulty.pack(pady=(0, 15))

        self.difficulty = tk.StringVar(value="Easy")

        for level in ("Easy", "Medium", "Hard"):
            tk.Radiobutton(
                difficulty, text=level, variable=self.difficulty,
                value=level, bg="#0F172A", fg="#F8FAFC",
                selectcolor="#1E293B", activebackground="#0F172A",
                activeforeground="#F8FAFC", font=("Segoe UI", 15)
            ).pack(anchor="w", pady=6)

        # Display the leaderboard for the selected difficulty.
        tk.Button(menu, text="Display Leaderboard", bg="#6366F1",
                  fg="#F8FAFC", font=("Segoe UI", 13, "bold"),
                  height=2, width=25, relief="flat",
                  command=lambda: self.app.show_leaderboard(
                      self.difficulty.get()
                  )
                  ).pack(pady=8)

        tk.Button(menu, text="Back", bg="#334155",
                  fg="#F8FAFC", font=("Segoe UI", 13, "bold"),
                  height=2, width=25, relief="flat",
                  command=lambda: self.app.show_frame("MainMenu")
                  ).pack(pady=8)