"""Defines the data model for algorithm benchmarking results.

This module provides the `BenchmarkResult` dataclass, which stores
the performance metrics collected during the execution of an LCS
algorithm.

Author: Sama Mobtasem
Date: December 2026
"""

from dataclasses import dataclass

@dataclass
class BenchmarkResult:
    """Represents the performance results of an algorithm execution.

    Attributes:
        algorithm (str): The name of the evaluated algorithm.
        input_size_a (int): The length of the first input sequence.
        input_size_b (int): The length of the second input sequence.
        execution_time_ms (float): The execution time in milliseconds.
        peak_memory_bytes (int): The peak allocated memory measured
                                 during execution, expressed in bytes.
        subsequence (str): The LCS returned by the algorithm.
        length (int): The length of the returned subsequence.
    """
    algorithm: str
    input_size_a: int
    input_size_b: int
    execution_time_ms: float
    peak_memory_bytes: int
    subsequence: str = ""
    length: int = 0
