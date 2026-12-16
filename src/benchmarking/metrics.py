"""Provides performance measurement utilities for LCS algorithms.

This module provides the `Metrics` class, which measures the execution
time and peak memory allocation of an algorithm independently from
its implementation.

Author: Sama Mobtasem
Date: December 2026
"""

import time
import tracemalloc

from src.algorithms.base import BaseAlgorithm


class Metrics:
    """Provides stateless performance measurement methods.

    Measures execution time and peak memory allocation separately
    to prevent memory tracing from affecting execution time
    measurements.
    """

    def measure_execution_time(self, algorithm: BaseAlgorithm, sequence_a: str, sequence_b: str) -> float:
        """Measures the execution time of an LCS algorithm.

        Args:
            algorithm (BaseAlgorithm): The algorithm to be evaluated.
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            float: The execution time in milliseconds.
        """

        # Record the starting time using a high-resolution timer.
        start_time = time.perf_counter()

        algorithm.solve(sequence_a, sequence_b)

        # Record the completion time of the algorithm.
        end_time = time.perf_counter()

        # Convert the elapsed time from seconds to milliseconds.
        return (end_time - start_time) * 1000

    def measure_peak_memory(self, algorithm: BaseAlgorithm, sequence_a: str, sequence_b: str) -> int:
        """Measures the peak memory allocation of an LCS algorithm.

        Args:
            algorithm (BaseAlgorithm): The algorithm to be evaluated.
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            int: The peak traced Python memory allocation in bytes.
        """
        # Enable memory allocation tracing before execution.
        tracemalloc.start()

        try:
            algorithm.solve(sequence_a, sequence_b)
            _, peak = tracemalloc.get_traced_memory()
            return peak
        finally:
            tracemalloc.stop()