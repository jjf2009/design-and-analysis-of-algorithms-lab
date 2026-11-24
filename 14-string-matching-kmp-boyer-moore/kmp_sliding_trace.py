"""
KMP step-by-step visualiser (Code Fragments 12.6 and 12.7)
T = gogooogbgobgogbgogogobgob , P = gobgob

Each row = one loop iteration = one comparison T[i] vs P[j].
The pattern is drawn under the text, with P[0] aligned to T[i-j],
so it slides right whenever the alignment (i-j) grows.
The compared character is shown in [brackets].
"""
T = "gogooogbgobgogbgogogobgob"
P = "gobgob"
CELL = 3                      # width of one character cell


def failure_function(P):
    """KMPFailureFunction(P) with a printed trace (Code Fragment 12.7)."""
    m = len(P)
    f = [0] * m
    i, j = 1, 0
    print("FAILURE FUNCTION")
    print(f"{'i':>2} {'j':>2}  {'P[j]':>4} {'P[i]':>4}   action")
    while i < m:
        if P[j] == P[i]:
            f[i] = j + 1
            act = f"match -> f({i})={j+1}, i++, j++"
            print(f"{i:>2} {j:>2}  {P[j]:>4} {P[i]:>4}   {act}")
            i += 1
            j += 1
        elif j > 0:
            act = f"mismatch, j>0 -> j=f({j-1})={f[j-1]}"
            print(f"{i:>2} {j:>2}  {P[j]:>4} {P[i]:>4}   {act}")
            j = f[j - 1]
        else:
            f[i] = 0
            act = f"mismatch, j=0 -> f({i})=0, i++"
            print(f"{i:>2} {j:>2}  {P[j]:>4} {P[i]:>4}   {act}")
            i += 1
    return f


def last_function(P):
    """Boyer-Moore last(); shown for reference only (KMP does not use it)."""
    return {c: max(k for k, ch in enumerate(P) if ch == c) for c in set(P)}


def row(offset, i, mark_ok):
    """Pattern line with P[0] under T[offset]; compared char in brackets."""
    j = i - offset
    cells = ""
    for k, ch in enumerate(P):
        if k == j:
            cells += f"[{ch}]".center(CELL)
        else:
            cells += f" {ch} ".center(CELL)
    return " " * (offset * CELL) + cells


def kmp_match(T, P, f):
    n, m = len(T), len(P)
    width = (n + 1) * CELL + 2           # column where the info panel starts
    print("\nKMP MATCH\n")
    print(" " * 6 + "".join(f"{k:^{CELL}}" for k in range(n)) + "   <- index")
    print(" " * 6 + "".join(f" {c} " for c in T) + "   <- T")
    print(" " * 6 + "-" * (n * CELL))
    print(f"{'':6}{'':{width-6}}{'step':>4} | {'i':^9} | {'j':^9} | action")

    i = j = 0
    step = 0
    while i < n:
        step += 1
        i0, j0 = i, j
        offset = i - j
        ok = P[j] == T[i]
        if ok:
            if j == m - 1:
                act = f"match -> j=m-1, FOUND at i-m+1 = {i-m+1}"
                line = row(offset, i, True)
                info = f"{step:>4} | {i0:>2} -> {i0:<3} | {j0:>2} -> {j0:<3} | {act}"
                print(f"{'':6}{line:<{width-6}}{info}")
                return i - m + 1
            i += 1
            j += 1
            act = "match -> i++, j++"
        elif j > 0:
            j = f[j - 1]
            act = f"mismatch -> j=f({j0-1})={j}, shift +{j0-j}"
        else:
            i += 1
            act = "mismatch, j=0 -> i++, shift +1"
        line = row(offset, i0, ok)
        info = f"{step:>4} | {i0:>2} -> {i:<3} | {j0:>2} -> {j:<3} | {act}"
        print(f"{'':6}{line:<{width-6}}{info}")
    return -1


if __name__ == "__main__":
    print(f"T = {T}  (n={len(T)})\nP = {P}  (m={len(P)})\n")
    print("last() (Boyer-Moore only, not used by KMP):", last_function(P), "\n")
    f = failure_function(P)
    print("\n j   :", *range(len(P)))
    print(" P[j]:", *P)
    print(" f(j):", *f)
    pos = kmp_match(T, P, f)
    print(f"\nResult: pattern first found at index {pos}" if pos >= 0
          else "\nResult: There is no substring of T matching P.")