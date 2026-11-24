"""
Experiment 14: Exact String Matching Algorithms
Knuth-Morris-Pratt (KMP) and Boyer-Moore (BM) Pattern Matching
Includes Failure Function Table, Last Occurrence Function Table, and Step-by-Step Alignment Traces.
"""

from kmp_matcher import kmp_match_with_trace
from boyer_moore_matcher import BMMatch


def run_demo():
    print("=" * 60)
    print("STRING MATCHING EXPERIMENT: KMP & BOYER-MOORE ALGORITHMS")
    print("=" * 60)

    # 1. Knuth-Morris-Pratt (KMP) Demo
    print("\n--- [1] Knuth-Morris-Pratt (KMP) Pattern Matching ---")
    t_kmp = "mmmucmcummuummucumcmcumcu"
    p_kmp = "mcumcu"
    print(f"Sample Text:    {t_kmp}")
    print(f"Sample Pattern: {p_kmp}\n")
    kmp_match_with_trace(t_kmp, p_kmp)

    # 2. Boyer-Moore (BM) Demo
    print("\n" + "=" * 60)
    print("\n--- [2] Boyer-Moore (BM) Pattern Matching ---")
    t_bm = "kckckrkrrckkrkcrrccckccrk"
    p_bm = "ckccrk"
    print(f"Sample Text:    {t_bm}")
    print(f"Sample Pattern: {p_bm}\n")
    BMMatch(t_bm, p_bm)


if __name__ == "__main__":
    choice = input("Run built-in lab benchmark traces? (Y/n): ").strip().lower()
    if choice in ("", "y", "yes"):
        run_demo()
    else:
        text = input("Enter text string: ").strip()
        pattern = input("Enter pattern to search: ").strip()
        if text and pattern:
            print("\n" + "=" * 50)
            print("KMP Trace:")
            print("=" * 50)
            kmp_match_with_trace(text, pattern)
            print("\n" + "=" * 50)
            print("Boyer-Moore Trace:")
            print("=" * 50)
            BMMatch(text, pattern)
        else:
            print("Text and pattern must be non-empty.")
