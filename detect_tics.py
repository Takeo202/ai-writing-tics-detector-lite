#!/usr/bin/env python3
"""Minimal zero-dependency CLI to flag overused AI writing tics and clichés."""

import argparse
import re
import sys


CLICHE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("delve", re.compile(r"\bdelv(?:e|es|ed|ing)\b", re.IGNORECASE)),
    ("tapestry", re.compile(r"\btapestr(?:y|ies)\b", re.IGNORECASE)),
    ("testament to", re.compile(r"\btestament to\b", re.IGNORECASE)),
    ("landscape", re.compile(r"\b(?:evolving |ever-changing |digital |modern )?landscape\b", re.IGNORECASE)),
    ("game-changer / game changer", re.compile(r"\bgame[- ]changer\b", re.IGNORECASE)),
    ("crucial / pivotal", re.compile(r"\b(?:crucial|pivotal) role\b", re.IGNORECASE)),
    ("in today's fast-paced world", re.compile(r"\bin today'?s (?:fast-paced |digital |ever-evolving )?world\b", re.IGNORECASE)),
    ("it's worth noting", re.compile(r"\bit'?s worth noting that\b", re.IGNORECASE)),
    ("at the end of the day", re.compile(r"\bat the end of the day\b", re.IGNORECASE)),
    ("unlock the full potential", re.compile(r"\bunlock (?:the )?(?:full )?potential\b", re.IGNORECASE)),
    ("embark on a journey", re.compile(r"\bembark(?:ing|ed)? on a journey\b", re.IGNORECASE)),
    ("foster / foster innovation", re.compile(r"\bfoster(?:ing|ed)?\b", re.IGNORECASE)),
]


def detect_tics(text: str) -> dict[str, object]:
    words = re.findall(r"\b[\w'-]+\b", text)
    word_count = len(words)
    em_dash_count = text.count("—")

    hits: list[tuple[str, int]] = []
    total_cliches = 0
    for label, pattern in CLICHE_PATTERNS:
        count = len(pattern.findall(text))
        if count > 0:
            hits.append((label, count))
            total_cliches += count

    density_per_1k = (total_cliches / word_count * 1000.0) if word_count else 0.0

    return {
        "words": word_count,
        "total_cliches": total_cliches,
        "density_per_1k": round(density_per_1k, 2),
        "em_dashes": em_dash_count,
        "hits": hits,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Detect overused AI writing clichés and stylistic tics."
    )
    parser.add_argument("input_file", nargs="?", help="Path to text file (reads stdin if omitted)")
    args = parser.parse_args()

    if args.input_file:
        with open(args.input_file, "r", encoding="utf-8", errors="replace") as f:
            content = f.read()
    else:
        content = sys.stdin.read()

    report = detect_tics(content)
    print(f"Words analyzed : {report['words']}")
    print(f"Cliché matches : {report['total_cliches']} ({report['density_per_1k']} per 1,000 words)")
    print(f"Em-dashes (—)  : {report['em_dashes']}")

    hits = report["hits"]
    assert isinstance(hits, list)
    if not hits:
        print("No default AI cliché tics detected.")
        return

    print("Detected tics:")
    for label, count in hits:
        print(f"  - {label}: {count}")


if __name__ == "__main__":
    main()
