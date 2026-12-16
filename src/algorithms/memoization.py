"""Implements the memoization approach for the Longest Common Subsequence.

This module provides the `Memoization` class, which solves the Longest
Common Subsequence (LCS) problem using a top-down dynamic programming
approach. Previously calculated results are stored in a dictionary
to avoid redundant recursive computations.

Author: Hassan Darwish
Date: December 2026
"""

from .base import BaseAlgorithm

class Memoization(BaseAlgorithm):
    """Memoization implementation of the LCS algorithm.

    Extends the recursive approach by caching previously calculated
    subproblems to avoid repeated computations.
    """

    def solve(self, sequence_a: str, sequence_b: str) -> tuple[str, int]:
        """Computes the longest common subsequence using memoization.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            tuple[str, int]: The longest common subsequence and its
                             length, respectively.
        """
        # Initialize a shared dictionary for all recursive calls.
        memo = {}
        subsequence = self._memoization_helper(sequence_a, sequence_b, memo)
        return subsequence, len(subsequence)

    def _memoization_helper(self, sequence_a: str, sequence_b: str, memo: dict) -> str:
            """Recursively computes and caches the longest common subsequence.

            Previously calculated subproblems are retrieved from the
            dictionary instead of being recomputed.

            Args:
                sequence_a (str): The first input sequence.
                sequence_b (str): The second input sequence.
                memo (dict): A dictionary mapping pairs of sequences
                             to their calculated longest common
                             subsequences.

            Returns:
                str: The longest common subsequence between the
                     two input sequences.
            """
            # Base case: No common subsequence exists if either
            # sequence is empty.
            if (len(sequence_a) == 0) or (len(sequence_b) == 0):
                return ""

            # Retrieve the result if the current subproblem has
            # already been calculated.
            if (sequence_a, sequence_b) in memo:
                return memo[(sequence_a, sequence_b)]

            # Matching case: Reduce both sequences and append the
            # matching character to preserve the original order.
            elif sequence_a[-1] == sequence_b[-1]:
                result = self._memoization_helper(sequence_a[:-1], sequence_b[:-1], memo) + sequence_a[-1]

            # Non-matching case: Explore both possible subproblems.
            else:
                result_a = self._memoization_helper(sequence_a[:-1], sequence_b, memo)
                result_b = self._memoization_helper(sequence_a, sequence_b[:-1], memo)

                # Select the subsequence with the greater length.
                if len(result_a) > len(result_b):
                    result = result_a
                else:
                    result = result_b

            # Cache the result of the current subproblem to prevent
            # redundant recursive computations.
            memo[(sequence_a, sequence_b)] = result
            return result