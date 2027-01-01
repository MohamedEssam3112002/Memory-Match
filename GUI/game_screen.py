"""Display the game board and handle graphical game interactions."""

import tkinter as tk
from tkinter import messagebox

from Core.constants import CARD_VALUES
from Core.card import CardState
from Core.game import Result
from Core.scoring import scoring

from .sound import play_sound


class GameFrame(tk.Frame):
    """Manage the game screen, card interactions, and live statistics."""

    def __init__(self, parent, app):
        """Initialize the game interface and load card images."""
        super().__init__(parent, bg="#0F172A")
        self.app = app
        self.game = None
        self.player_name = None
        self.is_locked = False

        # Track scheduled callbacks so they can be cancelled when needed.
        self.mismatch_hider = None
        self.stats_updating = None

        # Player information.
        self.name_label = tk.Label(
            self, text="", bg="#0F172A",
            fg="#F8FAFC", font=("Segoe UI", 18, "bold")
        )
        self.name_label.pack(pady=15)

        # Game statistics.
        self.stats_frame = tk.Frame(self, bg="#0F172A")
        self.stats_frame.pack(pady=10)

        self.attempts_var = tk.IntVar(value=0)
        self.matched_var = tk.IntVar(value=0)
        self.remaining_var = tk.IntVar(value=0)
        self.time_var = tk.StringVar(value="0.00")
        self.score_var = tk.IntVar(value=0)

        tk.Label(self.stats_frame, text="Attempts", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 14)
                 ).grid(row=0, column=0, padx=15)

        tk.Label(self.stats_frame, text="Matched", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 14)
                 ).grid(row=0, column=1, padx=15)

        tk.Label(self.stats_frame, text="Remaining", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 14)
                 ).grid(row=0, column=2, padx=15)

        tk.Label(self.stats_frame, text="Time", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 14)
                 ).grid(row=0, column=3, padx=15)

        tk.Label(self.stats_frame, text="Score", bg="#0F172A",
                 fg="#F8FAFC", font=("Segoe UI", 14)
                 ).grid(row=0, column=4, padx=15)

        tk.Label(self.stats_frame, textvariable=self.attempts_var,
                 bg="#0F172A", fg="#F8FAFC",
                 font=("Segoe UI", 16, "bold")
                 ).grid(row=1, column=0)

        tk.Label(self.stats_frame, textvariable=self.matched_var,
                 bg="#0F172A", fg="#F8FAFC",
                 font=("Segoe UI", 16, "bold")
                 ).grid(row=1, column=1)

        tk.Label(self.stats_frame, textvariable=self.remaining_var,
                 bg="#0F172A", fg="#F8FAFC",
                 font=("Segoe UI", 16, "bold")
                 ).grid(row=1, column=2)

        tk.Label(self.stats_frame, textvariable=self.time_var,
                 bg="#0F172A", fg="#F8FAFC",
                 font=("Segoe UI", 16, "bold")
                 ).grid(row=1, column=3)

        tk.Label(self.stats_frame, textvariable=self.score_var,
                 bg="#0F172A", fg="#F8FAFC",
                 font=("Segoe UI", 16, "bold")
                 ).grid(row=1, column=4)

        # Shared container for the board and game controls.
        self.content_frame = tk.Frame(self, bg="#0F172A")
        self.content_frame.pack(fill="both", expand=True)

        self.controls_frame = tk.Frame(self.content_frame, bg="#0F172A")
        self.controls_frame.pack(side="right", padx=15)

        tk.Button(self.controls_frame, text="Restart",
                  bg="#6366F1", fg="#F8FAFC",
                  font=("Segoe UI", 14, "bold"), width=15,
                  height=2, relief="flat",
                  command=self.restart_game
                  ).pack(pady=8)

        tk.Button(self.controls_frame, text="Main Menu",
                  bg="#6366F1", fg="#F8FAFC",
                  font=("Segoe UI", 14, "bold"), width=15,
                  height=2, relief="flat",
                  command=self.main_menu
                  ).pack(pady=8)

        # Card board.
        self.board_frame = tk.Frame(self.content_frame, bg="#0F172A")
        self.board_frame.pack(side="left", expand=True)

        self.card_buttons = {}

        # Keep references to images to prevent garbage collection.
        self.card_images = {}
        self._load_images()
        self.hidden_image = tk.PhotoImage(file="assets/football/hidden.png")

    def load_game(self, name, game):
        """Load a new game and rebuild the board."""
        self._cancel_pending_callbacks()

        self.game = game
        self.player_name = name
        self.is_locked = False

        self.name_label.configure(
            text=f"Player: {name} | "
                 f"Difficulty: {game.difficulty.name.title()}"
        )

        # Remove the previous game's card buttons.
        for widget in self.board_frame.winfo_children():
            widget.destroy()

        self.card_buttons.clear()

        self._build_board()
        self._update_stats()

    def _load_images(self):
        """Load and store the image associated with each card value."""
        for value in CARD_VALUES:
            self.card_images[value] = tk.PhotoImage(
                file=f"assets/football/{value}.png"
            )

    def _build_board(self):
        """Create card buttons according to the board dimensions."""
        board = self.game.board

        for row in range(board.rows):
            for col in range(board.cols):
                button = tk.Button(
                    self.board_frame, image=self.hidden_image,
                    width=110, height=110,
                    bg="#556CA1", activebackground="#485E93",
                    relief="flat", borderwidth=0,
                    highlightthickness=0, padx=0, pady=0,
                    command=lambda r=row, c=col: self.on_card_click(r, c)
                )

                button.grid(row=row, column=col, padx=3, pady=3)
                self.card_buttons[(row, col)] = button

    def on_card_click(self, row, col):
        """Handle a card selection and respond to its result."""
        if self.is_locked:
            return

        card = self.game.board.get_card(row, col)

        # Only hidden cards can be selected.
        if card.state != CardState.HIDDEN:
            return

        result = self.game.select_card(row, col)
        self._refresh_board()

        # Prioritize game completion over the final match sound.
        if self.game.is_finished:
            self.is_locked = True
            self._cancel_pending_callbacks()
            self._update_stats()

            play_sound("finish")
            self.app.show_game_over(self.player_name, self.game)
            return

        if result == Result.MISMATCHED:
            # Prevent further selections while the mismatched pair is visible.
            self.is_locked = True
            self.mismatch_hider = self.after(1000, self.hide_mismatched)
            play_sound("mismatch")

        elif result == Result.MATCHED:
            play_sound("match")

        elif result == Result.REVEALED:
            play_sound("reveal")

    def _refresh_board(self):
        """Update card images according to their current states."""
        board = self.game.board

        for row in range(board.rows):
            for col in range(board.cols):
                card = board.get_card(row, col)
                button = self.card_buttons[(row, col)]

                if card.state == CardState.HIDDEN:
                    button.configure(image=self.hidden_image)
                else:
                    button.configure(image=self.card_images[card.value])

    def _update_stats(self):
        """Refresh game statistics every 200 milliseconds while playing."""
        self.stats_updating = None

        self.attempts_var.set(self.game.attempts)
        self.matched_var.set(self.game.matched_pairs)
        self.remaining_var.set(self.game.remaining_pairs)
        self.score_var.set(scoring(self.game))
        self.time_var.set(f"{self.game.elapsed_time:.2f}")

        if not self.game.is_finished:
            self.stats_updating = self.after(200, self._update_stats)

    def hide_mismatched(self):
        """Hide mismatched cards and allow further selections."""
        self.mismatch_hider = None

        self.game.hide_mismatched_cards()
        self._refresh_board()
        self.is_locked = False

    def _cancel_pending_callbacks(self):
        """Cancel scheduled board and statistics updates."""
        if self.mismatch_hider is not None:
            self.after_cancel(self.mismatch_hider)
            self.mismatch_hider = None

        if self.stats_updating is not None:
            self.after_cancel(self.stats_updating)
            self.stats_updating = None

    def restart_game(self):
        """Confirm and restart the game with the same player and difficulty."""
        answer = messagebox.askyesno(
            title="Restart Game",
            message="Are you sure you want to restart?\n"
                    "Your progress will be lost.",
            parent=self
        )

        if answer:
            self._cancel_pending_callbacks()
            self.app.start_game(self.player_name, self.game.difficulty)

    def main_menu(self):
        """Confirm leaving the current game and return to the main menu."""
        answer = messagebox.askyesno(
            title="Return to Main Menu",
            message="Are you sure you want to return to the main menu?\n"
                    "Your progress will be lost.",
            parent=self
        )

        if answer:
            self.is_locked = True
            self._cancel_pending_callbacks()
            self.app.show_frame("MainMenu")