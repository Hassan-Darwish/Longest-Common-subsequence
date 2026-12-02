"""Defines the abstract base class for LCS algorithms.

This module provides the `BaseAlgorithm` abstract class, which serves
as an interface for all Longest Common Subsequence (LCS) algorithms.

Author: Hassan Darwish
Date: December 2026
"""

from abc import ABC, abstractmethod


class BaseAlgorithm(ABC):
    """Abstract base class for all LCS algorithms.

    All algorithms must inherit from this class and implement the
    `solve` method.
    """

    @abstractmethod
    def solve(
        self,
        sequence_a: str,
        sequence_b: str
    ) -> tuple[str, int]:
        """Computes the longest common subsequence between two sequences.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            tuple[str, int]: The longest common subsequence and its
                             length, respectively.
        """
        raise NotImplementedError