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

        elapsed_ms, _ = self.measure_execution(algorithm, sequence_a, sequence_b)
        return elapsed_ms

    def measure_execution(
        self, algorithm: BaseAlgorithm, sequence_a: str, sequence_b: str
    ) -> tuple[float, tuple[str, int]]:
        """Times one execution and retains the algorithm's result.

        Args:
            algorithm: The algorithm to be evaluated.
            sequence_a: The first input sequence.
            sequence_b: The second input sequence.

        Returns:
            The execution time in milliseconds and the algorithm's
            subsequence and length tuple.
        """
        start_time = time.perf_counter()
        solution = algorithm.solve(sequence_a, sequence_b)
        end_time = time.perf_counter()
        return (end_time - start_time) * 1000, solution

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