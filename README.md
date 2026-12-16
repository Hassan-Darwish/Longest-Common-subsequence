# LCS Algorithm Analyzer

A Tkinter desktop app for comparing four Longest Common Subsequence (LCS) algorithms on the same inputs. It displays the subsequence and length returned by each algorithm, plus Matplotlib bar charts for runtime and peak memory.

An LCS keeps characters in their original order, with gaps allowed. For example, `AAGTG` and `AACG` share an LCS of `AAG` with length 3. Different algorithms can return different subsequences when several answers have the same maximum length.

## Setup

The app was verified with Python 3.12. Run `python -m tkinter` to check that your Python installation has Tkinter. From the repository root, install the dependencies and launch the app.

```sh
python -m pip install -r requirements.txt
python main.py
```

## Compare algorithms

1. Choose **Custom** to enter the two sequences or **Random** to generate uppercase strings of the requested lengths.
2. Select any combination of **Brute Force**, **Recursive**, **Memoization**, and **Tabulation**. Set the repetition count from 1 to 20. The default is 5.
3. Click **Run comparison**. The table shows each solution, and the charts compare mean runtime in milliseconds and mean peak traced memory in KiB. The **Last run** fields show the exact inputs used.

Custom input is case-sensitive and accepts spaces and empty strings.

| Scope | Input limit |
| --- | --- |
| All algorithms | 200 characters per sequence |
| Brute Force | 12 characters in sequence A |
| Recursive | 18 characters across both sequences when both are nonempty |

For a quick demonstration, run all four algorithms with `AAGTG` and `AACG`. For longer inputs, select Memoization and Tabulation.

## Read the measurements

Each repetition runs the algorithm twice. The timing run uses a high-resolution clock without memory tracing. The memory run uses Python's `tracemalloc` to measure peak traced allocations. The app averages these samples separately. One KiB equals 1,024 bytes.

## Project documentation

- [Problem definition](docs/problem_definition.md)
- [Algorithm analysis](docs/algorithm_analysis.md)
- [Correctness](docs/correctness_proofs.md)
- [Benchmark procedure and demonstration](docs/empirical_analysis.md)
- [System architecture](docs/system_architecture.md)
