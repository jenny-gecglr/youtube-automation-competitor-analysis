#!/usr/bin/env python3
"""Find worn title words: words the flopped titles use at least as often as the ones that worked (step A4b).

  python -I -X utf8 scripts/find_worn_title_words.py <worked.txt> <flopped.txt>

Each file has one title per line, at least 5 titles in each. A word is reported when it is longer than
3 letters, appears in at least 2 flopped titles, and its share of the flopped titles is equal to or
higher than its share of the titles that worked. It is a warning for title ideas, not a ban, and it
does not say why a video flopped.

Exit code: 0 nothing reported (also when the lists are too short: NOT MEASURED), 1 at least one worn
word, 2 wrong use. Standard library only.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

WORD = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)*")
MIN_TITLES, MIN_FLOPPED, MIN_LETTERS = 5, 2, 4


def count_words(titles):
    """In how many titles each word appears (a word counts once per title)."""
    return Counter(word for title in titles
                   for word in {w.casefold() for w in WORD.findall(title)} if len(word) >= MIN_LETTERS)


def worn_words(worked, flopped):
    good, bad = count_words(worked), count_words(flopped)
    worn = [(word, good[word], n) for word, n in bad.items()
            if n >= MIN_FLOPPED and n * len(worked) >= good[word] * len(flopped)]
    return sorted(worn, key=lambda row: (-row[2], row[0]))


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("worked", help="titles that worked, one per line")
    parser.add_argument("flopped", help="titles that flopped, one per line")
    args = parser.parse_args()
    try:
        worked, flopped = ([line for line in Path(name).read_text(encoding="utf-8-sig").splitlines() if line.strip()]
                           for name in (args.worked, args.flopped))
    except (OSError, UnicodeDecodeError) as error:
        print("ERROR: %s" % error)
        return 2
    if min(len(worked), len(flopped)) < MIN_TITLES:
        print("NOT MEASURED: %d worked, %d flopped; each list needs at least %d titles"
              % (len(worked), len(flopped), MIN_TITLES))
        return 0
    worn = worn_words(worked, flopped)
    for word, good, bad in worn:
        print("WORN | %s | worked %d/%d | flopped %d/%d" % (word, good, len(worked), bad, len(flopped)))
    if not worn:
        print("CLEAN: no worn title word")
    return 1 if worn else 0


if __name__ == "__main__":
    sys.exit(main())
