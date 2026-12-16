# LCS Algorithm Analyzer

Compare Brute Force, Recursive, Memoization, and Tabulation on the same pair of sequences. The desktop app displays each algorithm's longest common subsequence, its length, and two performance charts.

## Run the app

Use Python 3.12, which is the version used to verify the app. Python needs Tk support. Run `python -m tkinter` to check that Tk opens a window.

```sh
python -m pip install -r requirements.txt
python main.py
```

## Run a comparison

1. Choose **Custom** to enter two strings or **Random** to generate two uppercase strings of the requested lengths.
2. Select at least one algorithm and enter the repetitions per metric. The default is five and the allowed range is 1–20.
3. Click **Run comparison**. The table shows each result, with runtime in milliseconds and mean peak traced memory in KiB. The input fields under **Last run** show the exact pair used, including the generated strings from a random run.

Inputs are case-sensitive and can be empty. Spaces in custom sequences count as characters. An empty result is shown as `''`. When two algorithms return different subsequences of the same maximum length, both may be correct.

| Limit | Applies to |
| --- | --- |
| 200 characters per sequence | All comparisons |
| 12 characters in sequence A | Brute Force |
| 18 characters combined when both sequences are nonempty | Recursive |

Each repetition runs the algorithm once for timing and again for peak traced memory. The charts report arithmetic means. Memory refers to allocations tracked by Python's `tracemalloc` and is expressed in KiB (1,024 bytes).

## Tests

```sh
python -m pip install pytest
python -m pytest
```

## Project notes

- [Problem definition](docs/problem_definition.md)
- [Algorithm analysis](docs/algorithm_analysis.md)
- [Correctness](docs/correctness_proofs.md)
- [Benchmark procedure and demonstration](docs/empirical_analysis.md)
- [System architecture](docs/system_architecture.md)
