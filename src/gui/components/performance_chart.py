"""Draws the runtime and memory comparison charts for the LCS analyzer.

This module provides the `PerformanceChart` class, which visualizes
the performance measurements of LCS algorithms using two Matplotlib
bar charts embedded within the Tkinter graphical interface.

Author: Amr Tarek
Date: December 2026
"""

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from src.models.benchmark_result import BenchmarkResult


class PerformanceChart:
    """Displays execution time and memory comparison charts.

    Visualizes the aggregated benchmark results of the evaluated
    algorithms using two independent bar charts within a single
    Matplotlib figure.

    Attributes:
        figure (Figure): The Matplotlib figure containing both charts.
        runtime_axis (Axes): The axis displaying mean execution time
                             in milliseconds.
        memory_axis (Axes): The axis displaying mean peak traced
                            memory allocation in KiB.
        canvas (FigureCanvasTkAgg): The canvas responsible for embedding
                                    the figure within Tkinter.
    """

    def __init__(self, parent):
        """Initializes and embeds the performance comparison charts.

        Args:
            parent: The parent Tkinter container in which the
                    charts are displayed.
        """
        # Initialize the figure containing both performance charts.
        self.figure = Figure(figsize=(8, 2.8), dpi=100, layout="constrained")

        # Construct two horizontally arranged subplots.
        self.runtime_axis, self.memory_axis = self.figure.subplots(1, 2)

        # Embed the Matplotlib figure within the Tkinter container.
        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # Initialize the charts without benchmark results.
        self.update([])

    def update(self, results: list[BenchmarkResult]) -> None:
        """Updates the charts using the collected benchmark results.

        Extracts the execution time and peak memory measurements
        from each benchmark result and displays them using the same
        algorithm order across both charts.

        Args:
            results (list[BenchmarkResult]): The aggregated performance
                                             results of the evaluated
                                             algorithms.
        """
        # Retrieve the display names of the evaluated algorithms.
        names = [result.algorithm.replace("BruteForce", "Brute Force") for result in results]

        # Define the configuration of each chart, including its axis,
        # measured values, title, measurement unit and display color.
        # Convert peak memory allocation from bytes to KiB.
        charts = (
            (self.runtime_axis, [result.execution_time_ms for result in results],
             "Mean runtime", "Milliseconds (ms)", "#286c7c"),
            (self.memory_axis, [result.peak_memory_bytes / 1024 for result in results],
             "Mean peak traced memory", "KiB", "#6956a5"),
        )

        for axis, values, title, unit, color in charts:

            # Clear the previous benchmark visualization.
            axis.clear()

            # Configure the chart title, measurement unit and grid.
            axis.set_title(title, loc="left")
            axis.set_ylabel(unit)
            axis.set_axisbelow(True)
            axis.grid(axis="y", alpha=0.25)
            axis.tick_params(axis="x", labelsize=8)

            # Display the performance measurements when results exist.
            if results:
                axis.bar(names, values, color=color, width=0.62)
                axis.set_ylim(bottom=0)

            # Display a placeholder before a benchmark is performed.
            else:
                axis.set_xticks([])
                axis.set_yticks([])
                axis.text(0.5, 0.5, "Run a comparison to see results",
                          ha="center", va="center", transform=axis.transAxes)

        # Schedule the canvas to redraw during the Tkinter event loop.
        self.canvas.draw_idle()