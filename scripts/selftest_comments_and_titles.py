#!/usr/bin/env python3
"""Self-test of fetch_comments.py and find_worn_title_words.py. No network is used.

yt-dlp is replaced by a small stand-in program that answers with invented comments.
Prints "SELFTEST OK n/n" and exits 0, or lists the failed cases and exits 1.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

STAND_IN = r'''
import json, sys
args = sys.argv[1:]
video = args[-1].rsplit("=", 1)[-1]
assert args[-1].startswith("https://www.youtube.com/watch?v="), args[-1]
assert "--write-comments" in args and "--skip-download" in args
assert "youtube:comment_sort=top;max_comments=7,all,50,5" in args, args
if video == "broken":
    sys.stderr.write("ERROR: video unavailable")
    sys.exit(1)
def c(text, likes=0, **more):
    return dict({"text": text, "like_count": likes, "author": "Invented Person", "author_id": "@invented", "parent": "root"}, **more)
import os
comments = [] if video == "silent" or os.path.exists(__file__ + ".off") else [
    c("How do I oil it?", 3), c("  how do i OIL it? ", 50), c("Thanks for watching", 900, author_is_uploader=True),
    c("Win here https://example.com", 800), c("Write to me on WhatsApp", 700), c("But mine\nstill stops", 12),
    c("@invented.person-1 same here", 5, parent="abc"), c("Mail me at me@example", None), c("", 4),
    c("Look at example.org/win", 600), c("My internet.me/ page is slow", 2), c("Write jane.doe@" + "example.com now", 1),
    c("@o\u2019neil.x\u00b7y agreed", 4)]
print(json.dumps({"id": video, "title": "Demo " + video, "channel": "Demo", "view_count": 10, "upload_date": "20260101", "comments": comments}))
'''


def run(script, *args):
    done = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(HERE / script)] + [str(a) for a in args],
                          capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout + done.stderr


def main():
    results = []

    def check(name, value, detail=""):
        results.append((name, bool(value), detail))

    with tempfile.TemporaryDirectory() as name:
        tmp = Path(name)
        fake = tmp / "fake_ytdlp.py"
        fake.write_text(STAND_IN, encoding="utf-8")
        out = tmp / "comments"
        code, text = run("fetch_comments.py", out, "https://www.youtube.com/watch?v=good", "silent",
                         "--max", "7", "--ytdlp", fake)
        check("comments: a good run exits with 0", code == 0, text)
        raw = (out / "good.json").read_text(encoding="utf-8") if (out / "good.json").exists() else "{}"
        kept = json.loads(raw).get("comments") or []
        texts = [c["text"] for c in kept]
        check("comments: most liked first", [c["likes"] for c in kept] == [12, 5, 4, 3, 2, 1, 0], raw)
        check("comments: a repeated comment is kept once", sum("oil" in t.lower() for t in texts) == 1, raw)
        check("comments: the channel owner's comment is dropped", "Thanks for watching" not in texts, raw)
        check("comments: comments with a link or WhatsApp are dropped",
              not any("example.com/" in t or "example.org" in t or "WhatsApp" in t for t in texts), raw)
        check("comments: a word that only ends like a link stays", "My internet.me/ page is slow" in texts, raw)
        check("comments: an e-mail address becomes [email]", "Write [email] now" in texts, raw)
        check("comments: a handle with special characters is masked whole", "@user agreed" in texts, raw)
        check("comments: line breaks become spaces", "But mine still stops" in texts, raw)
        check("comments: an @name becomes @user", "@user same here" in texts, raw)
        check("comments: other text with an @ sign stays", "Mail me at me@example" in texts, raw)
        check("comments: a reply is marked", [c["is_reply"] for c in kept if c["text"] == "@user same here"] == [True], raw)
        page = (out / "comments.md").read_text(encoding="utf-8")
        check("comments: no author name is saved", "nvented" not in raw + page, raw + page)
        check("comments: a video without comments says NO DATA", "Demo silent (silent) | NO DATA" in page, page)
        code, text = run("fetch_comments.py", out, "broken", "good", "--max", "7", "--ytdlp", fake)
        page = (out / "comments.md").read_text(encoding="utf-8")
        check("comments: an unreadable video exits with 1 and names the reason",
              code == 1 and "ERROR broken: ERROR: video unavailable" in text, text)
        check("comments: an unreadable video says NO DATA and the next one is still read",
              "## broken\nNO DATA" in page and "Demo good" in page, page)
        Path(str(fake) + ".off").write_text("", encoding="utf-8")
        code, text = run("fetch_comments.py", out, "good", "--max", "7", "--ytdlp", fake)
        check("comments: an empty answer does not wipe the comments saved earlier",
              "earlier run is kept" in text and (out / "good.json").read_text(encoding="utf-8") == raw, text)
        check("comments: --max 0 is refused", run("fetch_comments.py", out, "good", "--max", "0")[0] == 2)

        def words(worked, flopped):
            (tmp / "w.txt").write_text("\n".join(worked), encoding="utf-8")
            (tmp / "f.txt").write_text("\n\n".join(flopped), encoding="utf-8")
            return run("find_worn_title_words.py", tmp / "w.txt", tmp / "f.txt")

        plain = ["Oak desk", "Pine shelf", "Elm chair", "Ash table", "Fir bench"]
        code, text = words(["Secret oak"] + plain[1:], ["Secret aa", "SECRET bb", "cc", "dd", "ee"])
        check("words: a worn word is found, capitals do not matter",
              code == 1 and "WORN | secret | worked 1/5 | flopped 2/5" in text, text)
        code, text = words(["Secret oak", "Secret elm"] + plain[2:], ["Secret aa", "Secret bb", "cc", "dd", "ee"])
        check("words: an equal share counts as worn", code == 1 and "secret" in text, text)
        code, text = words(["Secret oak", "Secret elm", "Secret fir"] + plain[3:], ["Secret aa", "Secret bb", "cc", "dd", "ee"])
        check("words: a word used more by the titles that worked is clean", code == 0 and "CLEAN" in text, text)
        code, text = words(["Secret oak", "Secret elm"] + plain[2:],
                           ["Secret aa", "Secret bb", "cc", "dd", "ee", "ff", "gg", "hh"])
        check("words: shares are compared, not counts", code == 0, text)
        code, text = words(plain, ["Secret aa", "bb", "cc", "dd", "ee"])
        check("words: one flopped title is not enough", code == 0, text)
        code, text = words(plain, ["Secret secret aa", "bb", "cc", "dd", "ee"])
        check("words: a word counts once per title", code == 0, text)
        code, text = words(plain, ["The aa", "The bb", "cc", "dd", "ee"])
        check("words: words of 3 letters or fewer are left out", code == 0, text)
        code, text = words(plain[:4], ["Secret aa", "Secret bb", "cc", "dd", "ee"])
        check("words: a list under 5 titles is NOT MEASURED", code == 0 and "NOT MEASURED: 4 worked, 5 flopped" in text, text)
        check("words: a missing file exits with 2", run("find_worn_title_words.py", tmp / "none.txt", tmp / "f.txt")[0] == 2)

    failed = [(n, d) for n, ok, d in results if not ok]
    for name, detail in failed:
        print("FAILED %s -> %s" % (name, detail.strip()[-600:]))
    print("SELFTEST %s %d/%d" % ("OK" if not failed else "FAILED", len(results) - len(failed), len(results)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
