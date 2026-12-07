"""Anagram Solver — find anagrams of a word and unscramble letters.

Usage:
    python anagram_solver.py listen
    python anagram_solver.py --scramble race
"""
import argparse
from collections import Counter

WORDS = [
    "listen", "silent", "enlist", "tinsel", "inlets",
    "race", "care", "acre",
    "angel", "glean", "angle",
    "act", "cat", "tac",
    "stop", "pots", "tops", "spot", "post",
    "night", "thing",
    "earth", "heart", "hater",
    "dormitory", "dirty room",
    "astronomer", "moon starer",
    "elegant", "eagle", "agent",
    "dear", "read", "dare",
    "evil", "vile", "live", "veil",
    "stressed", "desserts",
    "save", "vase",
    "lemon", "melon",
    "below", "elbow", "bowel",
]


def is_anagram(word1, word2):
    """True if two words use exactly the same letters (ignoring spaces/case)."""
    clean = lambda w: Counter(w.lower().replace(" ", ""))
    return clean(word1) == clean(word2) and word1.lower() != word2.lower()


def find_anagrams(word):
    """Return all anagrams of `word` from the built-in word list."""
    return [w for w in WORDS if is_anagram(word, w)]


def can_form(word, letters):
    """True if `word` can be built from the given letters."""
    need = Counter(word.lower().replace(" ", ""))
    have = Counter(letters.lower().replace(" ", ""))
    return all(have[ch] >= n for ch, n in need.items())


def unscramble(letters):
    """Return all list words that can be formed from `letters`."""
    return [w for w in WORDS if can_form(w, letters)]


def main():
    parser = argparse.ArgumentParser(description="Find anagrams and unscramble words.")
    parser.add_argument("word", help="Word to find anagrams of")
    parser.add_argument("--scramble", action="store_true",
                        help="List every word formable from these letters")
    args = parser.parse_args()
    if args.scramble:
        results = unscramble(args.word)
        label = f"Words from '{args.word}'"
    else:
        results = find_anagrams(args.word)
        label = f"Anagrams of '{args.word}'"
    if results:
        print(f"{label}: {', '.join(results)}")
    else:
        print(f"{label}: none found.")


if __name__ == "__main__":
    main()
