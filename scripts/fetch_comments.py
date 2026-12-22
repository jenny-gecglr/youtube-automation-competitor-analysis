#!/usr/bin/env python3
"""Fetch the top comments of YouTube videos with yt-dlp, clean them and sort them by likes (step B1e).

  python -I -X utf8 scripts/fetch_comments.py <output folder> "<video link or id>" [...] [--max 300]

Dropped: comments by the channel owner, comments with a link or the word WhatsApp (mostly spam) and
repeated comments. The names of the people who wrote the comments are not saved; an @handle inside a
comment becomes @user and an e-mail address becomes [email].
Output: <video id>.json per video (all kept comments) and comments.md (the first 60 per video, for
the videos of the last run only). A video that cannot be read, or has no comments, is written down as
NO DATA, never filled in; comments saved by an earlier run are then kept.

Exit code: 0 every video was read, 1 at least one could not be read, 2 wrong use.
No API key, account or credits. For a video id that starts with "-" give the full link.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

IN_MD = 60
SPAM = re.compile(r"https?://|www\.|whatsapp|\b(?:t|wa)\.me/|\b[\w-]+\.(?:com|net|org|io|co|ly)/")
EMAIL = re.compile(r"[\w.+\-]+@[\w\-]+\.[\w.\-]+")
MENTION = re.compile(r"(?<![\w.])@[\w.\-\u00b7'\u2019]+")


def ytdlp_command(override=None):
    if override:
        return [sys.executable, override] if override.endswith(".py") else [override]
    command = [sys.executable, "-m", "yt_dlp"]
    if shutil.which("node"):
        command += ["--js-runtimes", "node"]
    return command


def fetch(command, url, most):
    """The video's metadata with its comments, or (None, reason)."""
    args = ["--skip-download", "--write-comments", "--dump-single-json", "--no-playlist", "--no-warnings",
            "--ignore-no-formats-error", "--extractor-args",
            "youtube:comment_sort=top;max_comments=%d,all,50,5" % most, url]
    try:
        done = subprocess.run(command + args, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=900)
        info = json.loads(done.stdout) if done.stdout.strip() else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        return None, str(error)
    if not isinstance(info, dict) or not info.get("id"):
        return None, (done.stderr.strip().splitlines() or ["no answer from yt-dlp"])[-1]
    return info, ""


def clean(raw):
    seen, kept = set(), []
    for comment in raw:
        text = " ".join((comment.get("text") or "").split())
        key = text.casefold()
        if not text or comment.get("author_is_uploader") or key in seen or SPAM.search(key):
            continue
        seen.add(key)
        text = MENTION.sub("@user", EMAIL.sub("[email]", text))
        kept.append({"likes": comment.get("like_count") or 0, "text": text,
                     "is_reply": comment.get("parent") not in (None, "root")})
    return sorted(kept, key=lambda c: -c["likes"])


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", help="output folder")
    parser.add_argument("videos", nargs="+", help="video links or ids")
    parser.add_argument("--max", type=int, default=300, help="comments to read per video (default 300)")
    parser.add_argument("--ytdlp", help="path to a yt-dlp program or .py file (default: python -m yt_dlp)")
    args = parser.parse_args()
    if args.max < 1:
        parser.error("--max must be at least 1")
    folder = Path(args.folder)
    folder.mkdir(parents=True, exist_ok=True)
    command = ytdlp_command(args.ytdlp)
    lines, failed = ["# Comments, most liked first", ""], 0
    for video in args.videos:
        url = video if video.startswith("http") else "https://www.youtube.com/watch?v=" + video
        info, reason = fetch(command, url, args.max)
        if info is None:
            print("ERROR %s: %s" % (video, reason))
            lines += ["## %s" % video, "NO DATA: could not be read", ""]
            failed += 1
            continue
        raw = info.get("comments") or []
        kept = clean(raw)
        saved = folder / (info["id"] + ".json")
        note = "" if raw else " | NO DATA (comments are off or could not be read)"
        if not raw and saved.exists():
            note += ", the file of an earlier run is kept"
        print("%s | read %d | kept %d%s | %s" % (info["id"], len(raw), len(kept), note, info.get("title")))
        record = {"id": info["id"], "title": info.get("title"), "channel": info.get("channel"),
                  "views": info.get("view_count"), "date": info.get("upload_date"), "comments": kept}
        if raw or not saved.exists():
            saved.write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        lines += ["## %s (%s)%s" % (info.get("title"), info["id"], note), ""]
        lines += ["- %d likes%s: %s" % (c["likes"], " (reply)" if c["is_reply"] else "", c["text"])
                  for c in kept[:IN_MD]] + [""]
    (folder / "comments.md").write_text("\n".join(lines), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
