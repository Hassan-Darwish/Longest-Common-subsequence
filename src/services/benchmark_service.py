"""Provides the benchmarking service for LCS algorithms.

This module provides the `BenchmarkService` class, which coordinates
the evaluation of multiple LCS algorithms using identical input
sequences and collects their performance measurements.

Author: Sama Mobtasem
Date: December 2026
"""

from src.algorithms.base import BaseAlgorithm
from src.models.benchmark_result import BenchmarkResult
from src.benchmarking.runner import Runner


class BenchmarkService:
    """Coordinates the benchmarking of multiple LCS algorithms.

    Attributes:
        runner (Runner): The benchmark runner responsible for executing
                         algorithms and aggregating their performance
                         measurements.
    """

    def __init__(self, repetitions: int = 5):
        """Initializes the benchmarking service.

        Args:
            repetitions (int): The number of repetitions performed
                               for each performance metric.
                               Defaults to 5.
        """
        self.runner = Runner(repetitions)

    def benchmark(self, algorithms: list[BaseAlgorithm],
                  sequence_a: str, sequence_b: str) -> list[BenchmarkResult]:
        """Benchmarks multiple algorithms using identical input sequences.

        Args:
            algorithms (list[BaseAlgorithm]): The algorithms to be
                                             evaluated.
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            list[BenchmarkResult]: The aggregated performance results
                                   of all evaluated algorithms.
        """
        results = []

        # Evaluate each algorithm using the same input sequences
        # to ensure a fair performance comparison.
        for algorithm in algorithms:
            result = self.runner.run(
                algorithm,
                sequence_a,
                sequence_b
            )

            # Collect the aggregated result of each algorithm.
            results.append(result)

        return results