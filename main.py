"""Launches the desktop LCS Algorithm Analyzer.

This module serves as the entry point of the application. It initializes
the Tkinter root window, creates the comparison interface and starts
the application's event loop.

Author: Amr Tarek
Date: December 2026
"""

import tkinter as tk

from src.gui.app import ComparisonWindow


def main() -> None:
    """Initializes and launches the graphical user interface."""

    # Initialize the root application window.
    root = tk.Tk()

    # Initialize the main algorithm comparison interface.
    ComparisonWindow(root)

    # Start the event loop to handle user interactions.
    root.mainloop()


if __name__ == "__main__":
    main()