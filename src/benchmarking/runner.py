"""Provides the benchmark runner for LCS algorithms.

This module provides the `Runner` class, which repeatedly evaluates
an algorithm on a given pair of sequences and aggregates the collected
performance measurements into a benchmark result.

Author: Sama Mobtasem
Date: December 2026
"""

from src.algorithms.base import BaseAlgorithm
from src.models.benchmark_result import BenchmarkResult
from .metrics import Metrics


class Runner:
    """Executes repeated performance measurements of LCS algorithms.

    Attributes:
        repetitions (int): The number of repetitions performed for
                           each performance metric.
        metrics (Metrics): The measurement object responsible for
                           collecting performance metrics.
    """

    def __init__(self, repetitions: int = 5):
        """Initializes the benchmark runner.

        Args:
            repetitions (int): The number of repetitions to perform.
                               Defaults to 5.

        Raises:
            ValueError: If repetitions is less than one.
        """
        if repetitions < 1:
            raise ValueError("repetitions must be at least 1")

        self.repetitions = repetitions
        self.metrics = Metrics()

    def run(self, algorithm: BaseAlgorithm,
            sequence_a: str, sequence_b: str) -> BenchmarkResult:
        """Benchmarks an algorithm on a given pair of sequences.

        Repeatedly measures execution time and peak memory allocation
        independently and calculates their arithmetic means.

        Args:
            algorithm (BaseAlgorithm): The algorithm to be evaluated.
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            BenchmarkResult: The aggregated performance measurements
                             of the evaluated algorithm.
        """

        execution_times: list[float] = []
        peak_memory_values: list[int] = []

        # Collect performance measurements over multiple repetitions.
        for _ in range(self.repetitions):
            elapsed_ms, (subsequence, length) = self.metrics.measure_execution(
                algorithm, sequence_a, sequence_b
            )
            execution_times.append(elapsed_ms)

            # Measure memory independently to prevent tracing
            # overhead from affecting execution time measurements.
            peak_memory_values.append(
                self.metrics.measure_peak_memory(
                    algorithm,
                    sequence_a,
                    sequence_b
                )
            )

        # Aggregate the collected measurements using arithmetic means.
        mean_execution_times = sum(execution_times) / len(execution_times)
        mean_peak_memory_values = int(sum(peak_memory_values) / len(peak_memory_values))

        # Construct a standardized result containing the algorithm
        # name, input sizes and aggregated performance measurements.
        return BenchmarkResult(
            algorithm.__class__.__name__,
            len(sequence_a),
            len(sequence_b),
            mean_execution_times,
            mean_peak_memory_values,
            subsequence,
            length
        )