"""Implements the recursive approach for the Longest Common Subsequence.

This module provides the `Recursive` class, which solves the Longest
Common Subsequence (LCS) problem by recursively breaking it down into
smaller subproblems and selecting the longest valid subsequence.

Author: Hassan Darwish
Date: December 2026
"""

from .base import BaseAlgorithm

class Recursive(BaseAlgorithm):
    """Recursive implementation of the LCS algorithm.

    Recursively compares the last characters of both sequences and
    reduces the problem into smaller subproblems until one of the
    sequences becomes empty.
    """

    def solve(self, sequence_a: str, sequence_b: str) -> tuple[str, int]:
        """Computes the longest common subsequence using recursion.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            tuple[str, int]: The longest common subsequence and its
                             length, respectively.
        """
        subsequence = self._recursive_helper(sequence_a, sequence_b)
        return subsequence, len(subsequence)

    def _recursive_helper(self, sequence_a: str, sequence_b: str) -> str:
            """Recursively computes the longest common subsequence.

            Compares the last characters of both sequences. If they
            match, both characters are removed and the matching
            character is included in the resulting subsequence.
            Otherwise, both possible subproblems are explored.

            Args:
                sequence_a (str): The first input sequence.
                sequence_b (str): The second input sequence.

            Returns:
                str: The longest common subsequence between the
                     two input sequences.
            """
            # Base case: No common subsequence can exist if either
            # sequence is empty.
            if (len(sequence_a) == 0) or (len(sequence_b) == 0):
                return ""

            # Matching case: Reduce both sequences and append the
            # matching character to preserve the original order.
            elif sequence_a[-1] == sequence_b[-1]:
                 return  self._recursive_helper(sequence_a[:-1], sequence_b[:-1]) + sequence_a[-1]

            # Non-matching case: Explore both possibilities by
            # excluding the last character of either sequence.
            else:
                result_a = self._recursive_helper(sequence_a[:-1], sequence_b)
                result_b = self._recursive_helper(sequence_a, sequence_b[:-1])

                # Return the subsequence with the greater length.
                if len(result_a) > len(result_b):
                    return result_a
                return result_b