"""
Longest Common Subsequence (LCS)
----------------------------------
Time:  O(m * n)
Space: O(m * n)

Finds the longest subsequence common to two sequences.
A subsequence preserves relative order but need not be contiguous.
"""


def lcs_length(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]


def lcs_string(s1: str, s2: str) -> str:
    """Return the actual LCS string by backtracking through the DP table."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    result = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            result.append(s1[i - 1])
            i -= 1; j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(result))


if __name__ == "__main__":
    # DNA strand comparison
    seq1 = "AGGTAB"
    seq2 = "GXTXAYB"
    print(f"Sequence 1: {seq1}")
    print(f"Sequence 2: {seq2}")
    print(f"LCS length: {lcs_length(seq1, seq2)}")
    print(f"LCS string: {lcs_string(seq1, seq2)}")
