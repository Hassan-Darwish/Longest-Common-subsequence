# System architecture

`main.py` starts Tkinter and constructs the comparison window. The window owns the input widgets, reflects the selected input mode, validates limits, and takes a snapshot of the requested comparison.

The window starts one worker when a valid run is submitted. The worker calls `BenchmarkService.benchmark` for the selected algorithms and the shared sequence pair. It posts results or an exception to a queue. The main thread checks the queue with Tkinter's `after` and updates the table, the Matplotlib charts, and the run button.

`BenchmarkService` sends each algorithm to `Runner` in order. For each repetition, `Metrics` times a solve with `perf_counter` and performs a separate solve under `tracemalloc`. The runner keeps the subsequence and length from the last timed solve and computes the mean of each metric. `BenchmarkResult` carries both metrics and the solution back to the window.

The algorithms implement `BaseAlgorithm.solve`. Each call returns `tuple[str, int]`. Any temporary data, including Memoization's cache and Tabulation's table, is local to the call.
