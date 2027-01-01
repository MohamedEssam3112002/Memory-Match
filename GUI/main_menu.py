"""Display the main menu and its navigation options."""

import tkinter as tk


class MainMenuFrame(tk.Frame):
    """Represent the main menu screen."""

    def __init__(self, parent, app):
        """Initialize the main menu and its navigation buttons."""
        super().__init__(parent, bg="#0F172A")
        self.app = app

        # Center the menu content within the screen.
        menu = tk.Frame(self, bg="#0F172A")
        menu.pack(expand=True)

        tk.Label(menu, text="Memory Match", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 32, "bold")
                 ).pack(pady=(0, 30))

        tk.Button(menu, text="Start Game", bg="#6366F1",
                  fg="#F8FAFC", font=("Segoe UI", 15),
                  width=20, height=3, relief="flat",
                  command=lambda: self.app.show_frame("GameSetup")
                  ).pack(pady=8)

        tk.Button(menu, text="Leaderboard", bg="#6366F1",
                  fg="#F8FAFC", font=("Segoe UI", 15),
                  width=20, height=3, relief="flat",
                  command=lambda: self.app.show_frame("LeaderboardDifficulty")
                  ).pack(pady=8)

        tk.Button(menu, text="Exit", bg="#6366F1",
                  fg="#F8FAFC", font=("Segoe UI", 15),
                  width=20, height=3, relief="flat",
                  command=self.app.confirm_exit
                  ).pack(pady=8)