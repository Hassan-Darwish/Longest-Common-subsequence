# Why the algorithms are correct

**Brute Force.** At each position in the first string, the generator includes and excludes that character. These choices enumerate every subsequence. The candidate check matches each character at the earliest available position in the second string. This leaves as much of the second string as possible for the remaining characters. Taking the longest accepted candidate therefore yields an LCS.

**Recursive.** An empty prefix has LCS length zero. If the last characters of two nonempty prefixes match, an optimal solution can include that character by extending an LCS of the prefixes with those characters removed. If the last characters differ, a common subsequence must leave at least one of the two final positions unused. Exploring both shorter pairs and taking the longer answer covers these possibilities.

**Memoization.** The solver uses the same recurrence as Recursive. Caching the result of a prefix pair preserves its value and avoids recomputing it during that call.

**Tabulation.** The table stores optimal prefix lengths. Each cell uses the same recurrence, and its dependencies have already been filled. Walking backward follows optimal predecessor cells and collects a character at each matching diagonal step. Reversing the collected characters restores their order.
