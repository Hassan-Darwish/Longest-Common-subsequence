"""Implements the tabulation approach for the Longest Common Subsequence.

This module provides the `Tabulation` class, which solves the Longest
Common Subsequence (LCS) problem using a bottom-up dynamic programming
approach. A two-dimensional table is constructed iteratively and
traversed backward to reconstruct the longest common subsequence.

Author: Yousef Tantawy
Date: December 2026
"""

from .base import BaseAlgorithm

class Tabulation(BaseAlgorithm):
    """Tabulation implementation of the LCS algorithm.

    Time Complexity: O(m * n)
    Space Complexity: O(m * n)

    Where m and n are the lengths of the first and second sequences,
    respectively.
    """

    def solve(self, sequence_a: str, sequence_b: str) -> tuple[str, int]:
        """Computes the longest common subsequence using tabulation.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            tuple[str, int]: The longest common subsequence and its
                             length, respectively.
        """

        # Initialize the DP table with an additional row and column
        # to represent the empty subsequences.
        dp = [[0] * (len(sequence_b) + 1) for _ in range(len(sequence_a) + 1)]

        # Iteratively solve the subproblems from the bottom up.
        for i in range(1, len(sequence_a)+ 1):
            for j in range(1, len(sequence_b) + 1):

                # Matching case: Extend the diagonal subproblem.
                if sequence_a[i - 1] == sequence_b[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1

                # Non-matching case: Select the greater length
                # from the upper and left subproblems.
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        subsequence = self._reconstruct_subsequence(
            sequence_a, sequence_b, dp
        )

        return subsequence, dp[len(sequence_a)][len(sequence_b)]

    def _reconstruct_subsequence(
        self,
        sequence_a: str,
        sequence_b: str,
        dp: list[list[int]]
    ) -> str:
        """Reconstructs the longest common subsequence from the DP table.

        Traverses the completed table backward, collecting matching
        characters until either sequence is exhausted.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.
            dp (list[list[int]]): The calculated DP table.

        Returns:
            str: The reconstructed longest common subsequence.
        """
        i = len(sequence_a)
        j = len(sequence_b)
        subsequence = []

        while i > 0 and j > 0:

            # Matching case: Collect the character and move diagonally.
            if sequence_a[i - 1] == sequence_b[j - 1]:
                subsequence.append(sequence_a[i - 1])
                i -= 1
                j -= 1

            # Move toward the subproblem with the greater LCS length.
            elif dp[i - 1][j] > dp[i][j - 1]:
                i -= 1

            else:
                j -= 1

        # Reverse the collected characters since the table was
        # traversed from the end toward the beginning.
        subsequence.reverse()

        return "".join(subsequence)