# Algorithm analysis

Let `m` and `n` be the lengths of the first and second input strings.

| Algorithm | Approach | Main costs in this implementation |
| --- | --- | --- |
| Brute Force | Enumerates subsequences of the first string and searches for each in the second. | Generates 2^m candidates and stores them. Checking one candidate can take O(mn) time because the search restarts for each character. |
| Recursive | Recursively tries the shorter prefix pairs after a mismatch. | The number of calls can grow exponentially. Python string slicing and concatenation also contribute to runtime and memory. |
| Memoization | Caches solved prefix pairs during one call. | At most O(mn) nonempty prefix pairs are cached. String keys and stored subsequences add costs beyond the number of dictionary entries. |
| Tabulation | Fills a table of prefix lengths and walks backward to reconstruct an LCS. | The table has (m+1)(n+1) entries. Reconstruction takes O(m+n) steps. |

The benchmark includes subsequence reconstruction and any temporary data allocation in `solve`.
