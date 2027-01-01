"""Entry point for the graphical Memory Match application."""

import tkinter as tk
from .app import MemoryMatchApp


def main():
    """Initialize and run the graphical application."""
    root = tk.Tk()
    app = MemoryMatchApp(root)
    app.run()


if __name__ == "__main__":
    main()