"""Display ranked game results in a scrollable table."""

import tkinter as tk
from tkinter import ttk


class LeaderboardFrame(tk.Frame):
    """Represent the leaderboard results screen."""

    def __init__(self, parent, app):
        """Initialize the leaderboard table and navigation controls."""
        super().__init__(parent, bg="#0F172A")
        self.app = app

        self.title_label = tk.Label(
            self, text="Leaderboard", bg="#0F172A",
            fg="#F8FAFC", font=("Segoe UI", 26, "bold")
        )
        self.title_label.pack(pady=25)

        # Create a container for the results table and scrollbar.
        table_frame = tk.Frame(self, bg="#0F172A")
        table_frame.pack(fill="both", expand=True, padx=25, pady=10)

        # Configure the table's font, headings, and row height.
        style = ttk.Style()

        style.configure("Leaderboard.Treeview",
                        font=("Segoe UI", 14),
                        rowheight=35)

        style.configure("Leaderboard.Treeview.Heading",
                        font=("Segoe UI", 14, "bold"))

        self.table = ttk.Treeview(
            table_frame,
            columns=("name", "attempts", "time", "score"),
            show="headings",
            style="Leaderboard.Treeview",
            selectmode="none"
        )

        # Define column headings.
        self.table.heading("name", text="Player Name")
        self.table.heading("attempts", text="Attempts")
        self.table.heading("time", text="Elapsed Time")
        self.table.heading("score", text="Score")

        # Configure column widths and alignment.
        self.table.column("name", width=200, anchor="center")
        self.table.column("attempts", width=100, anchor="center")
        self.table.column("time", width=120, anchor="center")
        self.table.column("score", width=100, anchor="center")

        # Connect the vertical scrollbar to the table.
        scrollbar = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.table.yview
        )
        self.table.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y")
        self.table.pack(side="left", fill="both", expand=True)

        tk.Button(self, text="Back", bg="#334155",
                  fg="#F8FAFC", font=("Segoe UI", 13, "bold"),
                  width=20, height=2, relief="flat",
                  command=lambda: self.app.show_frame("LeaderboardDifficulty")
                  ).pack(pady=20)

    def load_leaderboard(self, difficulty, filtered_results):
        """Display the ranked results for the selected difficulty."""
        self.title_label.configure(text=f"{difficulty} Leaderboard")

        # Clear previously displayed results.
        for item in self.table.get_children():
            self.table.delete(item)

        # Populate the table with the selected difficulty's ranked results.
        for result in filtered_results:
            self.table.insert("", "end", values=(
                result["Player Name"],
                result["Attempts"],
                f"{result['Elapsed Time']:.2f}",
                result["Score"]
            ))