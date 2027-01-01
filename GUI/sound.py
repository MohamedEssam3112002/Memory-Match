"""Provide sound effects for game events on Windows."""

import random
import winsound
from pathlib import Path


def play_sound(event):
    """Play a random sound associated with the given game event."""
    folder = Path("assets") / event
    sounds = list(folder.glob("*.wav"))

    # Skip playback if no sound files are available.
    if not sounds:
        return

    sound = random.choice(sounds)

    # Play the sound without blocking the graphical interface.
    try:
        winsound.PlaySound(
            str(sound),
            winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_NODEFAULT
        )

    except RuntimeError:
        # Allow the game to continue if audio playback fails.
        print(f"Warning: Could not play sound '{sound}'.")


def stop_sound():
    """Stop the currently playing sound."""
    winsound.PlaySound(None, 0)