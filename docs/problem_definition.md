# Problem definition

Given two strings, find a longest string that can be formed from both by deleting characters while preserving their order. The retained characters can be separated by gaps. The solver returns the subsequence and its length.

For example, the LCS of `AAGTG` and `AACG` is `AAG` of length 3. Some input pairs have multiple optimal answers. If either input is empty, the answer is the empty string of length 0.
