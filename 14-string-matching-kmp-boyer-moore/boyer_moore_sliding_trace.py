"""
Boyer-Moore (BMMatch, Code Fragment 12.4) step-by-step visualiser
T = yqyyyoooqqqyqooyyqyooooyq , P = ooooyq

Each row = one loop iteration = one comparison T[i] vs P[j].
The pattern is drawn under the text with P[0] under T[i-j]; the compared
character is in [brackets]. BM compares right-to-left, starting at j = m-1.
"""
T = "kckckrkrrckkrkcrrccckccrk"
P = "ckccrk"
CELL = 3


def last_function(P, alphabet):
    """last(c) = index of rightmost occurrence of c in P, else -1."""
    last = {c: -1 for c in alphabet}
    for k, ch in enumerate(P):
        last[ch] = k
    return last


def row(offset, j):
    cells = ""
    for k, ch in enumerate(P):
        cells += f"[{ch}]".center(CELL) if k == j else f" {ch} ".center(CELL)
    return " " * (offset * CELL) + cells


def bm_match(T, P, last):
    n, m = len(T), len(P)
    width = n * CELL + 2
    print("\nBM MATCH\n")
    print(" " * 6 + "".join(f"{k:^{CELL}}" for k in range(n)) + "   <- index")
    print(" " * 6 + "".join(f" {c} " for c in T) + "   <- T")
    print(" " * 6 + "-" * (n * CELL))
    print(f"{'':6}{'':{width}}{'step':>4} | {'i':^9} | {'j':^9} | action")

    i, j = m - 1, m - 1
    step = 0
    while i <= n - 1:
        step += 1
        i0, j0 = i, j
        offset = i0 - j0
        line = row(offset, j0)
        if P[j] == T[i]:
            if j == 0:
                act = f"match, j=0 -> FOUND at index {i}"
                info = f"{step:>4} | {i0:>2} -> {i0:<3} | {j0:>2} -> {j0:<3} | {act}"
                print(f"{'':6}{line:<{width}}{info}")
                return i
            i -= 1
            j -= 1
            act = "match -> i--, j--"
        else:
            l = last[T[i]]
            jump = m - min(j, 1 + l)
            i = i + jump
            j = m - 1
            if j0 < 1 + l:
                case = f"case (b) j<1+l"
            else:
                case = f"case (a) 1+l<=j"
            act = (f"mismatch, last({T[i0]})={l}, {case}: "
                   f"i += m-min({j0},{1+l}) = +{jump}, j=m-1")
        new_offset = i - j
        shift = new_offset - offset
        sh = f"  [shift {shift:+d}]" if shift else ""
        info = f"{step:>4} | {i0:>2} -> {i:<3} | {j0:>2} -> {j:<3} | {act}{sh}"
        print(f"{'':6}{line:<{width}}{info}")
    return -1


if __name__ == "__main__":
    print(f"T = {T}  (n={len(T)})\nP = {P}  (m={len(P)})\n")
    last = last_function(P, set(T) | set(P))
    print("LAST FUNCTION")
    print(" c      :", *sorted(last))
    print(" last(c):", *[last[c] for c in sorted(last)])
    print(" (any character not in P has last = -1)")
    print("\n P index:", *range(len(P)))
    print(" P      :", *P)
    pos = bm_match(T, P, last)
    print(f"\nResult: pattern first found at index {pos}" if pos >= 0
          else "\nResult: There is no substring of T matching P.")