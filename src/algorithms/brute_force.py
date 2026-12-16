"""Implements the brute force approach for the Longest Common Subsequence.

This module provides the `BruteForce` class, which generates all possible
subsequences of the first sequence and checks their existence in the
second sequence to determine the longest common subsequence.

Author: Yousef Tantawy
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
        subsequences = self._create_subsequences(sequence_a)
        longest = ''

        # Evaluate each generated subsequence against the second sequence.
        for subsequence in subsequences:
            last_idx = -1
            matched = 0

            for char_a in subsequence:
                for j, char_b in enumerate(sequence_b):
                    if char_a == char_b and j > last_idx:
                        last_idx = j
                        matched += 1
                        break

            # A candidate is valid only if all its characters are matched.
            if matched == len(subsequence):
                if len(subsequence) > len(longest):
                    longest = subsequence

        return longest, len(longest)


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