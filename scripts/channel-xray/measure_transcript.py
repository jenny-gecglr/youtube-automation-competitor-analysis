#!/usr/bin/env python3
"""Measure what a transcript sounds like: who it talks to, which markers it uses, where the calls to action sit.

  python measure_transcript.py <transcript.txt> [--markers my-markers.json] [--json out.json]

No punctuation is needed, so raw subtitle text works. The marker lists are English and
rough: they are for comparing channels, not for verdicts. A markers file replaces a
list by name: {"markers": {"story": ["..."]}, "calls_to_action": {"subscribe": ["..."]}}.
"""
import argparse
import os
import datetime
import json
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script folder itself
import xray_lib as lib  # noqa: E402

STOP = set("the a an and or of to in is it that this you your for on are was be as with at by not what how why do does "
           "can will from but if its we they i he she so then there here our just like when which who would could "
           "about into than them his her their have has had been were all one more some out up no yes very also".split())

MARKERS = {
    "question_words": ["why", "what if", "how can", "what happens", "have you ever", "is it really"],
    "examples_and_analogies": ["imagine", "think about", "like a", "it's like", "as if", "for example", "suppose"],
    "story_and_history": ["story", "once", "was born", "years ago", "century", "discovered", "experiment"],
    "honest_hedging": ["not quite", "simplified", "in a sense", "strictly speaking", "isn't really", "we don't know"],
    "hype": ["shocking", "you won't believe", "mind blowing", "mind-blowing", "insane", "nobody"],
    "tied_to_now": ["this week", "breaking", "just announced", "latest", "yesterday", "recently", "this year", "today's"],
    "timeless": ["always", "for centuries", "ever since", "fundamental", "timeless", "no matter"],
}
CALLS = {
    "subscribe": ["subscribe", "subscribing", "notification", "notifications"],
    "comment": ["comment", "comments", "let me know", "tell us"],
    "like": ["like the video", "like this video", "hit like", "thumbs up", "like button"],
    "earlier_video": ["our video on", "earlier video", "check out our", "previous video"],
    "next_video": ["next video", "next one", "see you next time", "next time"],
}


def phrase(text):
    """Whole words only, so 'exam' does not match inside 'example'."""
    return re.compile(r"(?<!\w)%s(?!\w)" % r"\s+".join(map(re.escape, text.lower().split())))


def hits(text, phrases):
    """Start of every match. A match inside or across another counts once ('see you next time', 'next time')."""
    starts, end = [], 0
    for first, last in sorted((m.span() for p in phrases for m in phrase(p).finditer(text)),
                              key=lambda span: (span[0], -span[1])):
        if first >= end:
            starts.append(first)
        end = max(end, last)
    return starts


def measure(text, markers=None, calls=None, this_year=None):
    markers = dict(MARKERS, **(markers or {}))
    calls = dict(CALLS, **(calls or {}))
    year = this_year or datetime.date.today().year
    markers["tied_to_now"] = markers["tied_to_now"] + [str(year - 1), str(year)]
    lowered = text.lower().replace("’", "'")
    words = re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", lowered)
    total = len(words)
    if total < 50:
        raise lib.InputError("the transcript has %d words; at least 50 are needed" % total)
    count = Counter(words)

    def per_thousand(number):
        return round(number / total * 1000, 1)

    def position(offset):
        return round(len(lowered[:offset].split()) / len(lowered.split()) * 100)

    tokens = lowered.split()
    size = max(1, len(tokens) // 10)
    tenths = []
    for index in range(10):
        part = " ".join(tokens[index * size:(index + 1) * size if index < 9 else len(tokens)])
        tenths.append({"part": "%d-%d%%" % (index * 10, index * 10 + 10),
                       **{name: len(hits(part, markers[name]))
                          for name in ("question_words", "examples_and_analogies", "story_and_history")}})
    return {
        "words": total,
        "different_words_percent": round(len(count) / total * 100, 1),
        "pronouns_per_1000": {
            "you": per_thousand(sum(count[w] for w in ("you", "your", "you're", "you've", "you'll"))),
            "we": per_thousand(sum(count[w] for w in ("we", "our", "us", "we're", "we've"))),
            "I": per_thousand(sum(count[w] for w in ("i", "my", "me", "i'm", "i've"))),
        },
        "markers_per_1000": {name: per_thousand(len(hits(lowered, found))) for name, found in markers.items()},
        "years_mentioned": len(re.findall(r"\b(1[6-9]\d\d|20\d\d)\b", lowered)),
        "calls_to_action_at_percent": {name: sorted({position(o) for o in hits(lowered, found)})
                                       for name, found in calls.items()},
        "first_150_words": " ".join(text.split()[:150]),
        "most_repeated_words": Counter(w for w in words if w not in STOP and len(w) > 3).most_common(10),
        "by_tenths": tenths,
    }


def main(argv=None):
    lib.utf8_stdio()
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("transcript")
    parser.add_argument("--markers", help="JSON file that replaces marker lists")
    parser.add_argument("--json", help="also write the result to this file")
    args = parser.parse_args(argv)
    try:
        custom = lib.read_json(args.markers) if args.markers else {}
        result = measure(lib.read_text(args.transcript), custom.get("markers"), custom.get("calls_to_action"))
    except lib.InputError as error:
        print(error)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=1))
    if args.json:
        lib.write_json(args.json, result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
