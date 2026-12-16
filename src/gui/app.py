"""Provides the Tkinter comparison window for the LCS analyzer.

This module provides the `ComparisonWindow` class, which is responsible
for collecting user inputs, selecting algorithms, initiating benchmark
executions and displaying their performance results.

Benchmark executions are performed on a separate worker thread to
avoid blocking the Tkinter event loop.

Author: Amr Tarek
Date: December 2026
"""

import tkinter as tk
from queue import Empty, Queue
from threading import Thread
from tkinter import ttk

from src.algorithms.base import BaseAlgorithm
from src.algorithms.brute_force import BruteForce
from src.algorithms.memoization import Memoization
from src.algorithms.recursive import Recursive
from src.algorithms.tabulation import Tabulation
from src.benchmarking.input_generator import input_generator
from src.gui.components.performance_chart import PerformanceChart
from src.models.benchmark_result import BenchmarkResult
from src.services.benchmark_service import BenchmarkService


# Map display names to their corresponding algorithm classes.
ALGORITHMS = {
    "Brute Force": BruteForce,
    "Recursive": Recursive,
    "Memoization": Memoization,
    "Tabulation": Tabulation,
}

# Define input restrictions to prevent excessively expensive
# benchmark executions, particularly for exponential algorithms.
MAX_LENGTH = 200
MAX_BRUTE_FORCE_LENGTH = 12
MAX_RECURSIVE_TOTAL = 18
MAX_REPETITIONS = 20


class ComparisonWindow:
    """Provides the main graphical interface for algorithm comparison.

    Collects custom or randomly generated input sequences, allows the
    selection of algorithms and displays their calculated subsequences
    alongside their performance measurements.

    Attributes:
        root (tk.Tk): The main Tkinter application window.
        _mode (tk.StringVar): The selected input generation mode.
        _custom_a (tk.StringVar): The first user-provided sequence.
        _custom_b (tk.StringVar): The second user-provided sequence.
        _random_a (tk.StringVar): The requested first sequence length.
        _random_b (tk.StringVar): The requested second sequence length.
        _repetitions (tk.StringVar): The number of benchmark repetitions.
        _selected (dict[str, tk.BooleanVar]): Stores the selection state
                                            of each available algorithm.
        _used_a (tk.StringVar): The first sequence used in the last run.
        _used_b (tk.StringVar): The second sequence used in the last run.
        _status (tk.StringVar): The current benchmarking status message.
        _outcomes (Queue): Transfers benchmark results or exceptions
                           from the worker thread to the main thread.
        _input_frames (dict): Maps input modes to their corresponding
                              graphical frames.
        _run_button (ttk.Button): Initiates a benchmark comparison.
        _results (ttk.Treeview): Displays the benchmark result table.
        _chart (PerformanceChart): Displays the performance charts.
    """

    def __init__(self, root: tk.Tk):
        """Initializes the comparison window and its graphical components.

        Args:
            root (tk.Tk): The main Tkinter application window,
                          responsible for managing the event loop.
        """
        self.root = root
        root.title("LCS Algorithm Analyzer")
        root.geometry("1040x760")
        root.minsize(780, 700)

        # Initialize the variables associated with the input controls.
        self._mode = tk.StringVar(root, value="Custom")
        self._custom_a = tk.StringVar(root, value="AAGTG")
        self._custom_b = tk.StringVar(root, value="AACG")
        self._random_a = tk.StringVar(root, value="8")
        self._random_b = tk.StringVar(root, value="8")
        self._repetitions = tk.StringVar(root, value="5")

        # Enable all available algorithms by default.
        self._selected = {name: tk.BooleanVar(root, value=True) for name in ALGORITHMS}

        # Initialize the variables associated with benchmark results.
        self._used_a = tk.StringVar(root)
        self._used_b = tk.StringVar(root)
        self._status = tk.StringVar(root, value="Choose your inputs and run a comparison.")

        # Use a thread-safe queue to transfer benchmark outcomes
        # without modifying Tkinter widgets from the worker thread.
        self._outcomes: Queue[list[BenchmarkResult] | Exception] = Queue()

        # Initialize the main content container.
        content = ttk.Frame(root, padding=(20, 14))
        content.pack(fill="both", expand=True)
        content.columnconfigure(0, weight=1)
        content.rowconfigure(4, weight=1)

        ttk.Label(content, text="LCS Algorithm Analyzer",
                  font=("TkDefaultFont", 18, "bold")).grid(sticky="w", pady=(0, 8))

        # Construct the input controls and result display.
        self._build_inputs(content)
        self._build_results(content)

        # Initialize the performance chart in a separate frame.
        chart_frame = ttk.Frame(content)
        chart_frame.grid(row=4, column=0, sticky="nsew", pady=(8, 0))
        self._chart = PerformanceChart(chart_frame)

    def _build_inputs(self, parent: ttk.Frame) -> None:
        """Constructs the input fields and benchmarking controls.

        Provides controls for selecting the input mode, entering
        sequences, specifying random sequence lengths, selecting
        algorithms and configuring benchmark repetitions.

        Args:
            parent (ttk.Frame): The parent content frame in which
                                the input controls are constructed.
        """
        controls = ttk.LabelFrame(parent, text="Benchmark inputs", padding=10)
        controls.grid(row=1, column=0, sticky="ew")
        controls.columnconfigure(1, weight=1)

        # Construct the input mode selector and associate its
        # selection event with the corresponding display handler.
        ttk.Label(controls, text="Mode").grid(row=0, column=0, sticky="w", padx=(0, 8))
        mode = ttk.Combobox(controls, textvariable=self._mode, state="readonly",
                            values=("Custom", "Random"), width=10)
        mode.grid(row=0, column=1, sticky="w")
        mode.bind("<<ComboboxSelected>>", self._show_mode)

        # Construct the custom input fields for manually entered
        # sequences.
        custom = ttk.Frame(controls)
        custom.columnconfigure(1, weight=1)

        for row, variable in enumerate((self._custom_a, self._custom_b)):
            ttk.Label(custom, text=f"Sequence {'AB'[row]}").grid(
                row=row, column=0, sticky="w", padx=(0, 8)
            )
            ttk.Entry(custom, textvariable=variable).grid(
                row=row, column=1, sticky="ew", pady=2
            )

        # Construct the random input fields, allowing the user
        # to independently specify both sequence lengths.
        random = ttk.Frame(controls)

        for column, variable in enumerate((self._random_a, self._random_b)):
            ttk.Label(random, text=f"Length {'AB'[column]}").grid(
                row=0, column=2 * column, sticky="w", padx=(0, 8)
            )
            ttk.Spinbox(random, from_=0, to=MAX_LENGTH, width=5,
                        textvariable=variable).grid(row=0, column=2 * column + 1, padx=(0, 16))

        # Associate each input mode with its corresponding frame.
        self._input_frames = {"Custom": custom, "Random": random}
        self._show_mode()

        # Construct the algorithm selection controls.
        options = ttk.Frame(controls)
        options.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(6, 3))

        for name, selected in self._selected.items():
            ttk.Checkbutton(options, text=name, variable=selected).pack(side="left", padx=(0, 10))

        # Construct the repetition control and benchmark button.
        run_controls = ttk.Frame(controls)
        run_controls.grid(row=3, column=0, columnspan=2, sticky="ew")

        ttk.Label(run_controls, text="Repetitions").pack(side="left", padx=(0, 8))
        ttk.Spinbox(run_controls, from_=1, to=MAX_REPETITIONS, width=5,
                    textvariable=self._repetitions).pack(side="left")

        self._run_button = ttk.Button(run_controls, text="Run comparison", command=self._start)
        self._run_button.pack(side="right")

    def _build_results(self, parent: ttk.Frame) -> None:
        """Constructs the graphical benchmark result display.

        Displays the input sequences used during the last benchmark,
        the current execution status and the performance measurements
        of each evaluated algorithm.

        Args:
            parent (ttk.Frame): The parent content frame in which
                                the result components are constructed.
        """
        used = ttk.Frame(parent)
        used.grid(row=2, column=0, sticky="ew", pady=8)
        used.columnconfigure(1, weight=1)

        # Display the actual sequences used during the last benchmark.
        # These fields remain read-only to preserve the input snapshot.
        for row, variable in enumerate((self._used_a, self._used_b)):
            ttk.Label(used, text=f"Last run · {'AB'[row]}").grid(
                row=row, column=0, sticky="w", padx=(0, 8)
            )
            ttk.Entry(used, textvariable=variable, state="readonly").grid(
                row=row, column=1, sticky="ew", pady=1
            )

        ttk.Label(used, textvariable=self._status, wraplength=700).grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(4, 0)
        )

        # Initialize the container responsible for displaying
        # the benchmark result table.
        table = ttk.Frame(parent)
        table.grid(row=3, column=0, sticky="ew")
        table.columnconfigure(0, weight=1)

        # Define the identifier, display label and width of each column.
        columns = (
            ("algorithm", "Algorithm", 130),
            ("subsequence", "LCS", 265),
            ("length", "Length", 60),
            ("runtime", "Mean runtime (ms)", 145),
            ("memory", "Mean peak traced (KiB)", 155),
        )

        self._results = ttk.Treeview(table, columns=[column[0] for column in columns],
                                     show="headings", height=4)

        # Configure the table headings and column alignment.
        for key, label, width in columns:
            self._results.heading(key, text=label)
            self._results.column(key, width=width, minwidth=width,
                                 anchor="e" if key in ("length", "runtime", "memory") else "w",
                                 stretch=(key == "subsequence"))

        self._results.grid(row=0, column=0, sticky="ew")

        # Provide horizontal scrolling for results exceeding
        # the available display width.
        scrollbar = ttk.Scrollbar(table, orient="horizontal", command=self._results.xview)
        scrollbar.grid(row=1, column=0, sticky="ew")
        self._results.configure(xscrollcommand=scrollbar.set)

    def _show_mode(self, _event: tk.Event | None = None) -> None:
        """Updates the displayed fields according to the input mode.

        Hides the existing input frames and displays only the frame
        associated with the currently selected input mode.

        Args:
            _event (tk.Event | None): The optional Tkinter combobox
                                      selection event.
        """
        # Hide all available input frames.
        for frame in self._input_frames.values():
            frame.grid_remove()

        # Display the frame associated with the selected mode.
        self._input_frames[self._mode.get()].grid(
            row=1, column=0, columnspan=2, sticky="ew", pady=(4, 0)
        )

    def _sequences(self) -> tuple[str, str]:
        """Retrieves the input sequences for the benchmark.

        Returns manually entered sequences when the custom mode is
        selected. Otherwise, validates the requested sequence lengths
        and generates a random pair of sequences.

        Returns:
            tuple[str, str]: The first and second input sequences,
                             respectively.

        Raises:
            ValueError: If the requested random sequence lengths
                        are invalid or exceed the permitted limits.
        """
        if self._mode.get() == "Custom":
            return self._custom_a.get(), self._custom_b.get()

        # Convert the user-provided sequence lengths into integers.
        try:
            size_a = int(self._random_a.get())
            size_b = int(self._random_b.get())

        except ValueError:
            raise ValueError("Random lengths must be whole numbers.") from None

        # Validate the requested lengths before generating sequences.
        if not (0 <= size_a <= MAX_LENGTH and 0 <= size_b <= MAX_LENGTH):
            raise ValueError(f"Random lengths must be between 0 and {MAX_LENGTH}.")

        return input_generator(size_a, size_b)

    def _start(self) -> None:
        """Validates the benchmark configuration and initiates execution.

        Collects the selected algorithms, input sequences and repetition
        count. Once validated, the benchmark is executed on a separate
        worker thread to keep the graphical interface responsive.
        """
        # Prevent multiple benchmark executions from running
        # simultaneously.
        if self._run_button.instate(("disabled",)):
            return

        # Retrieve the algorithms selected by the user.
        selected = [name for name, checked in self._selected.items() if checked.get()]

        if not selected:
            self._status.set("Select at least one algorithm.")
            return

        # Validate the number of benchmark repetitions.
        try:
            repetitions = int(self._repetitions.get())

        except ValueError:
            self._status.set("Repetitions must be a whole number.")
            return

        if not 1 <= repetitions <= MAX_REPETITIONS:
            self._status.set(f"Use between 1 and {MAX_REPETITIONS} repetitions.")
            return

        # Retrieve the input sequences and validate their lengths
        # according to the computational limits of the selected
        # algorithms.
        try:
            sequence_a, sequence_b = self._sequences()
            validate_lengths(selected, len(sequence_a), len(sequence_b))

        except ValueError as error:
            self._status.set(str(error))
            return

        # Disable the benchmark button until execution completes.
        self._run_button.state(["disabled"])

        # Preserve the actual input sequences and clear the results
        # of the previous benchmark.
        self._used_a.set(repr(sequence_a))
        self._used_b.set(repr(sequence_b))
        self._results.delete(*self._results.get_children())
        self._chart.update([])
        self._status.set(f"Running {repetitions} repetitions per metric…")

        # Instantiate the selected algorithm implementations.
        algorithms = [ALGORITHMS[name]() for name in selected]

        # Execute the benchmarking service on a separate thread
        # instead of blocking the main Tkinter event loop.
        Thread(target=self._benchmark, args=(algorithms, sequence_a, sequence_b, repetitions),
               daemon=True).start()

        # Schedule the main thread to periodically check whether
        # the worker thread has completed its execution.
        self.root.after(100, self._poll_results, repetitions)

    def _benchmark(
        self, algorithms: list[BaseAlgorithm], sequence_a: str, sequence_b: str, repetitions: int
    ) -> None:
        """Executes the benchmarking service on the worker thread.

        Transfers the calculated benchmark results or any raised
        exception to the main thread through a thread-safe queue.

        Args:
            algorithms (list[BaseAlgorithm]): The selected algorithms
                                             to be evaluated.
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.
            repetitions (int): The number of measurements performed
                               for each performance metric.
        """
        try:
            results = BenchmarkService(repetitions).benchmark(algorithms, sequence_a, sequence_b)

        # Transfer execution failures to the main thread so they
        # can be displayed through the graphical interface.
        except Exception as error:
            self._outcomes.put(error)

        # Transfer successful benchmark results without directly
        # accessing any Tkinter widgets from the worker thread.
        else:
            self._outcomes.put(results)

    def _poll_results(self, repetitions: int) -> None:
        """Retrieves and displays completed benchmark results.

        Periodically checks the outcome queue without blocking the
        Tkinter event loop. Once an outcome becomes available, the
        result table, performance charts and status are updated
        from the main thread.

        Args:
            repetitions (int): The number of measurements performed
                               for each performance metric.
        """
        # Attempt to retrieve the worker's outcome without blocking
        # the main application thread.
        try:
            outcome = self._outcomes.get_nowait()

        # If execution has not completed, schedule another check
        # after 100 milliseconds.
        except Empty:
            self.root.after(100, self._poll_results, repetitions)
            return

        # Re-enable the benchmark button after execution completes.
        self._run_button.state(["!disabled"])

        # Display execution failures instead of attempting to
        # process them as benchmark results.
        if isinstance(outcome, Exception):
            self._status.set(f"Benchmark failed. {outcome}")
            return

        # Populate the result table with each algorithm's calculated
        # subsequence, length and performance measurements.
        for result in outcome:
            self._results.insert("", "end", values=(
                result.algorithm.replace("BruteForce", "Brute Force"),
                repr(result.subsequence),
                result.length,
                f"{result.execution_time_ms:.6f}",
                f"{result.peak_memory_bytes / 1024:.3f}",
            ))

        # Update the performance charts and display the final
        # benchmark execution status.
        self._chart.update(outcome)
        self._status.set(f"Compared {len(outcome)} algorithms · {repetitions} repetitions per metric.")


def validate_lengths(selected: list[str], size_a: int, size_b: int) -> None:
    """Validates input lengths against algorithm-specific restrictions.

    Applies general input length restrictions alongside stricter
    restrictions for brute force and naive recursion due to their
    exponential worst-case time complexities.

    Args:
        selected (list[str]): The names of the selected algorithms.
        size_a (int): The length of the first input sequence.
        size_b (int): The length of the second input sequence.

    Raises:
        ValueError: If either sequence exceeds the general input
                    limit or the computational restrictions of
                    any selected algorithm.
    """
    # Apply the general input length restriction.
    if max(size_a, size_b) > MAX_LENGTH:
        raise ValueError(f"Each sequence can have at most {MAX_LENGTH} characters.")

    # Restrict the first sequence for brute force because the number
    # of generated subsequences grows exponentially with its length.
    if "Brute Force" in selected and size_a > MAX_BRUTE_FORCE_LENGTH:
        raise ValueError(f"Brute Force allows at most {MAX_BRUTE_FORCE_LENGTH} characters "
                         "in sequence A. Shorten A or deselect Brute Force.")

    # Restrict the combined length of nonempty sequences for naive
    # recursion due to its exponential number of recursive calls.
    if ("Recursive" in selected and size_a and size_b
            and size_a + size_b > MAX_RECURSIVE_TOTAL):
        raise ValueError(f"Recursive allows at most {MAX_RECURSIVE_TOTAL} characters "
                         "across two nonempty sequences. Shorten the inputs or deselect Recursive.")