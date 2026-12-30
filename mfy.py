"""Rank Markdown lines for a small, source-linked agent context."""
import argparse
import json
import re
import sys
import unicodedata
from heapq import nsmallest
from pathlib import Path


def words(text):
    return set(re.findall(r"\w+", unicodedata.normalize("NFC", text).casefold()))


def matches(root, terms):
    for path in root.rglob("*.md"):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        try:
            if path.is_symlink() or not path.is_file() or path.stat().st_size > 1048576:
                continue
            lines = path.read_text(encoding="utf-8-sig").splitlines()
        except (OSError, UnicodeError):
            print(f"Skipped unreadable note: {rel!r}", file=sys.stderr)
            continue
        metadata = bool(lines and lines[0].strip() == "---")
        for number, line in enumerate(lines, 1):
            if metadata:
                if number > 1 and line.strip() in ("---", "..."):
                    metadata = False
                continue
            line = line.strip()
            score = len(terms & words(line))
            if score:
                yield {"source": rel.as_posix(), "line": number,
                       "score": score, "text": line[:400]}


def search(root, query, limit=5):
    terms = words(query)
    if not terms or not root.is_dir() or root.is_symlink() or not 1 <= limit <= 50:
        raise ValueError("Use a real directory, a word query and a limit of 1-50.")
    return nsmallest(limit, matches(root, terms),
                     key=lambda r: (-r["score"], r["source"], r["line"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("query")
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    try:
        print(json.dumps(search(args.folder, args.query, args.limit),
                         ensure_ascii=False, indent=2))
    except ValueError as exc:
        parser.error(str(exc))
