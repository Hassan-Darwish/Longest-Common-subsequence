# Benchmark procedure

Use the same repetition count and algorithm selection when comparing repeated runs. Close other busy applications when measuring small inputs. For a repeatable run, enter one of the example pairs below in Custom mode or copy the two strings from a previous random run.

| Sequence A | Sequence B | Purpose |
| --- | --- | --- |
| `AAGTG` | `AACG` | Demonstrates a shared subsequence of length 3. |
| `ABCBDAB` | `BDCABA` | Demonstrates that equally long answers can differ. The optimal length is 4. |
| `AAAAAAAAA` | `BBBBBBBBB` | Produces an empty LCS and exercises the Recursive mismatch branches. |
| Empty | `ACGT` | Demonstrates the boundary case. |
| `ACGT` repeated 30 times | `AGCT` repeated 30 times | Compares Memoization and Tabulation with two 120-character inputs. Deselect Brute Force and Recursive. |

Begin the demonstration with all four algorithms on the classic example, then compare the disjoint and larger DP examples. The charts use independent scales. Compare bars within each chart and use the table to read exact displayed values.

The runtime mean comes from solves performed without memory tracing. The memory mean comes from a separate set of solves with tracing enabled. It describes peak traced Python allocations, measured after the input strings have already been created. Tracing is process-wide, so other Python activity may contribute to a sample. Small runtime differences can vary with scheduling, machine load, and Python version.
