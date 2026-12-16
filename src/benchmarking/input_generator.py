"""Provides random input sequences for algorithm benchmarking.

This module generates pairs of random uppercase character sequences
of specified lengths to evaluate the performance and scalability
of LCS algorithms.

Author: Sama Mobtasem
Date: December 2026
"""

import random
import string

def input_generator(sequence_a_size: int, sequence_b_size: int) -> tuple[str, str]:
    """Generates two random sequences of specified lengths.

    Args:
        sequence_a_size (int): The length of the first sequence.
        sequence_b_size (int): The length of the second sequence.

    Returns:
        tuple[str, str]: The two randomly generated sequences,
                         respectively.
    """
    sequence_a = ""
    sequence_b = ""

    # Generate the first sequence using random uppercase characters.
    for i in range(sequence_a_size):
        sequence_a += random.choice(string.ascii_uppercase)

    # Generate the second sequence independently.
    for i in range(sequence_b_size):
        sequence_b += random.choice(string.ascii_uppercase)

    return sequence_a,sequence_b