def lcs(s1: str, s2: str) -> tuple[list[list[int]], str]:
    """Compute the LCS DP matrix and reconstruct the longest common subsequence."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Backtrack to find the LCS string
    i, j = m, n
    subseq = []
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            subseq.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    subseq.reverse()
    return dp, "".join(subseq)


def print_dp_matrix(dp: list[list[int]], s1: str, s2: str) -> None:
    """Print the full DP matrix with row and column character headers."""
    col_headers = ["", "ε"] + list(s2)
    print("\nDP Matrix:")
    print(" ".join(f"{h:>3}" for h in col_headers))
    print("-" * (4 * len(col_headers)))

    row_labels = ["ε"] + list(s1)
    for i, row in enumerate(dp):
        line = [f"{row_labels[i]:>3}"] + [f"{val:>3}" for val in row]
        print(" ".join(line))


def main() -> None:
    s1 = "GTCCTCG"
    s2 = "GTTCCTGTGTG"

    print(f"String 1: {s1}")
    print(f"String 2: {s2}")

    dp, subsequence = lcs(s1, s2)
    print_dp_matrix(dp, s1, s2)

    print(f"\nLength of LCS: {dp[len(s1)][len(s2)]}")
    print(f"Longest Common Subsequence: {subsequence}")


if __name__ == "__main__":
    main()
