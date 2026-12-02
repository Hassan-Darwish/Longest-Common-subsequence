"""Implements the brute force approach for the Longest Common Subsequence.

This module provides the `BruteForce` class, which generates all possible
subsequences of the first sequence and checks their existence in the
second sequence to determine the longest common subsequence.

Author: Hassan Darwish
Date: December 2026
"""

from .base import BaseAlgorithm


class BruteForce(BaseAlgorithm):
    """Brute force implementation of the LCS algorithm.

    Generates all possible subsequences of the first sequence and
    evaluates each candidate against the second sequence.

    Time Complexity: O(2^m * m * n)
    Space Complexity: O(2^m * m)

    Where m and n are the lengths of the first and second sequences,
    respectively.
    """

    def solve(self, sequence_a: str, sequence_b: str) -> tuple[str, int]:
        """Computes the longest common subsequence using exhaustive search.

        Args:
            sequence_a (str): The first input sequence.
            sequence_b (str): The second input sequence.

        Returns:
            tuple[str, int]: The longest common subsequence and its
                             length, respectively.
        """
        all_possibilities = []
        subsequences = self._create_subsequences(sequence_a)

        # Evaluate each generated subsequence against the second sequence.
        for subsequence in subsequences:
            idx_list = [-1]
            char_list = []
            i = 0

            while i < len(subsequence):
                for j, char_b in enumerate(sequence_b):

                    # Ensure that matched characters preserve their
                    # relative order in the second sequence.
                    if subsequence[i] == char_b and j > idx_list[-1]:
                        char_list.append(char_b)
                        idx_list.append(j)
                        break

                i += 1

            # A candidate is valid only if all its characters are matched.
            if len(char_list) == len(subsequence):
                all_possibilities.append(
                    ("".join(char_list), len(idx_list) - 1)
                )

        # Select the valid subsequence with the maximum length.
        return max(all_possibilities, key=lambda x: x[1])

    def _create_subsequences(self, sequence: str) -> list[str]:
        """Generates all possible subsequences of the given sequence.

        Iteratively constructs subsequences by considering two
        possibilities for each character: including or excluding it
        from the previously generated subsequences.

        Args:
            sequence (str): The input sequence.

        Returns:
            list[str]: All possible subsequences, including the empty
                       subsequence. Duplicate subsequences may exist
                       if the input contains repeated characters.
        """
        subsequences = [""]

        for char in sequence:
            new_subsequences = []

            # Generate new subsequences by including the current
            # character in each previously generated subsequence.
            for sub in subsequences:
                new_subsequences.append(sub + char)

            # Preserve both possibilities: including and excluding
            # the current character.
            subsequences.extend(new_subsequences)

        return subsequences