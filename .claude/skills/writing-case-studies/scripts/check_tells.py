#!/usr/bin/env python3
"""Flag banned words, phrases and punctuation in a draft.

Usage: python3 check_tells.py FILE [FILE ...]

Reads ../references/banned.txt. Skips YAML frontmatter, HTML tags, code spans
and fenced code. Prints file:line: matched text  (note) for each hit and exits 1
if there were any, so a clean draft exits 0.
"""
import re
import sys
from pathlib import Path

BANNED = Path(__file__).resolve().parent.parent / "references" / "banned.txt"


def load_rules():
    rules = []
    for raw in BANNED.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        pattern, _, note = raw.partition("  #")
        rules.append((re.compile(pattern.strip(), re.IGNORECASE), note.strip()))
    return rules


def prose_lines(text):
    """Yield (line number, line) for prose only."""
    lines = text.splitlines()
    in_front = bool(lines) and lines[0].strip() == "---"
    in_fence = False
    for n, line in enumerate(lines, 1):
        if in_front:
            if n > 1 and line.strip() == "---":
                in_front = False
            continue
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = re.sub(r"<[^>]+>", " ", line)  # HTML tags and attributes
        line = re.sub(r"`[^`]*`", " ", line)  # code spans
        yield n, line


def main(paths):
    rules = load_rules()
    hits = 0
    for path in paths:
        for n, line in prose_lines(Path(path).read_text(encoding="utf-8")):
            for rule, note in rules:
                for m in rule.finditer(line):
                    hits += 1
                    suffix = f"  ({note})" if note else ""
                    print(f"{path}:{n}: {m.group(0).strip()!r}{suffix}")
    print(f"{hits} hit(s)", file=sys.stderr)
    return 1 if hits else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
