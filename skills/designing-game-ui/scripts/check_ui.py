"""Mechanical check for the text on a game screen: every UI string must be a name, a verb, a count or a prompt.

    python check_ui.py FILE [FILE ...]   check every line of the files as one on-screen UI string
    python check_ui.py -                 check strings on stdin, one per line

A UI string is a name ("Old Harbor"), a verb on a button ("Try it"), a count ("7 / 9") or a prompt, a glyph and a
verb ("A Equip"). A full stop inside a name ("Mr. Finch") or a number ("1.5") is fine.
FAIL lines exit 1: more than MAX_WORDS words, sentence punctuation, a colon, a semicolon, parentheses or a dash.
Text is not banned, only kept to what is enough: a string the picture alone would leave ambiguous stays when its line
ends with " # " and the reason, as in "Hold to skip # a ring alone does not say hold", and is listed as KEPT.
Leave out the content (dialogue, signs, item descriptions) and the messages: they are sentences by nature.
Blank lines and lines that start with # are skipped. Exit 2 means a usage error, which includes no input at all.
"""
import argparse
import re
import sys
from pathlib import Path

MAX_WORDS = 3
FAILED_EXIT_CODE = 1
USAGE_EXIT_CODE = 2

# Titles and units that end in a full stop inside a name. A lookbehind needs a fixed width, so each is tried on its own.
ABBREVIATIONS = ("Mr", "Mrs", "Ms", "Dr", "Prof", "Capt", "Sgt", "St", "Lv")

# Each rule names what the string is doing instead of naming a thing, a verb or a prompt.
RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile("".join(rf"(?<!\b{word})" for word in ABBREVIATIONS) + r"[.!?](?=[.!?]*(?:\s|$))"),
     "a sentence: draw it, or move it to the notes"),
    (re.compile(r":(?!\d)|;"),
     "an explanation after a colon or a semicolon: keep the name, draw the rest or move it to the notes"),
    (re.compile(r"[()\[\]]"), "a note in brackets: draw it, or move it to the notes"),
    (re.compile(r"\s[-–—]\s|[–—]"), "a dash joining two thoughts: keep one"),
    (re.compile(r",\s"), "a list or a clause after a comma: one name per label"),
]

REASON_MARK = re.compile(r"\s+#(?:\s+|$)")


def check_string(text: str, where: str) -> list[str]:
    """The FAIL lines for one on-screen string."""
    problems = [message for pattern, message in RULES if pattern.search(text)]
    words = len(text.split())
    if words > MAX_WORDS:
        problems.append(f"{words} words, over {MAX_WORDS}: a label is a name, a verb or a glyph and a verb")
    return [f"{where}: FAIL: {message}  | {text[:110]}" for message in problems]


def split_reason(line: str) -> tuple[str, str]:
    """The on-screen string, and the reason the picture alone is not enough, if the line gives one."""
    text, *rest = REASON_MARK.split(line, maxsplit=1)
    return text.strip(), "".join(rest).strip()


def read_source(name: str) -> tuple[str, str]:
    """The name to report and the text of one input; the name "-" means stdin."""
    if name == "-":
        return "stdin", sys.stdin.buffer.read().decode("utf-8-sig", errors="replace")
    return name, Path(name).read_text(encoding="utf-8-sig", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="check_ui.py",
        description="Check that every on-screen UI string is a name, a verb or a glyph and a verb.",
        epilog="exit codes: 0 clean, 1 a FAIL line, 2 a usage error (no input counts).")
    parser.add_argument("inputs", nargs="*", metavar="FILE", help='a file with one UI string per line; "-" reads stdin')
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as stop:  # argparse exits for -h and for a bad argument
        return stop.code if isinstance(stop.code, int) else USAGE_EXIT_CODE
    if not args.inputs:
        parser.print_help()
        return USAGE_EXIT_CODE
    try:
        sources = [read_source(name) for name in args.inputs]
    except OSError as error:
        print(f"check_ui.py: cannot read {error.filename}: {error.strerror}", file=sys.stderr)
        return USAGE_EXIT_CODE
    strings = 0
    fails: list[str] = []
    kept: list[str] = []
    for name, text in sources:
        for number, line in enumerate(text.splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            strings += 1
            shown, reason = split_reason(line)
            where = f"{name}:{number}"
            problems = check_string(shown, where)
            if problems and reason:
                kept.append(f"{where}: KEPT: {reason}  | {shown[:110]}")
            else:
                fails.extend(problems)
    for line in [*kept, *fails]:
        print(line)
    print(f"{strings} {'string' if strings == 1 else 'strings'}, {len(fails)} fail, {len(kept)} kept with a reason")
    return FAILED_EXIT_CODE if fails else 0


if __name__ == "__main__":
    # the strings being checked can hold characters the console's code page cannot encode
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")
    sys.exit(main())
