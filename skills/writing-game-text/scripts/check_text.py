"""Mechanical checks for a game's player-facing text: what must never ship, and what a person should judge.

    python check_text.py [--kind KIND] FILE [FILE ...]   check every line of the files as one text
    python check_text.py --kind KIND -                   check a draft on stdin, one text per line

FAIL lines exit 1: an em dash, an en dash used as a dash, and a term from BANNED_TERMS. WARN lines are for a person to
judge, and tags like [p10] point at references/patterns.md. Exit 2 means a usage error, which includes no input at all.
A clean run is necessary, not sufficient: read the patterns as well.

The three lists under "Filled in by each game" (WRONG_NAMES, DESIGN_WORDS, BANNED_TERMS) start empty. They belong to one game, so fill them in the copy of this skill
that lives in that game's project. The script reads them at every check, so filling a list in is the only step.
"""
import argparse
import re
import sys
from collections.abc import Iterable
from pathlib import Path

Rule = tuple[re.Pattern[str], str]

# ---- Filled in by each game ------------------------------------------------------------------------------------

# p7, one name per thing: pairs of (a name the game does not use, the name it uses), as in ("gold", "coins").
# Matched as whole words, ignoring case; list a plural on its own. A match is a WARN, because the word may be right
# in another sense.
WRONG_NAMES: list[tuple[str, str]] = []

# p8, design and engine words that never reach the player, as in "tick", "proc", "aggro", "spawn weight". Matched like
# WRONG_NAMES, so list "ticks" as well as "tick". A WARN.
DESIGN_WORDS: list[str] = []

# Names and terms the game must not use at all: another game's or franchise's names, trademarks, a working title
# that was dropped. Matched as whole words, ignoring case, with a plural "s" allowed. A match is a FAIL.
BANNED_TERMS: list[str] = []

# Soft limits in characters, a guess at what fits a typical box. Once the game's boxes exist, set these to what
# really fits. A ui text has none: a label is short by its own rule.
MAX_LENGTH = {"message": 80, "help": 200, "description": 110, "sign": 140, "spoken": 120}

# Words in capitals that are not shouting: abbreviations, stats and button names. Add the game's own.
CAPITALS_ALLOWED = {"OK", "UI", "HUD", "NPC", "ID", "HP", "MP", "SP", "XP", "EXP", "LV", "KO",
                    "LB", "RB", "LT", "RT", "ZL", "ZR"}

# ---- End of the lists ------------------------------------------------------------------------------------------

KINDS = {
    "ui": "names, labels and buttons, a few words each",
    "message": "one sentence on what just happened or why not (a status, an error, a notice, a confirmation)",
    "help": "a tutorial prompt, a hint, a tooltip, a quest objective, a help entry",
    "description": "an item's, ability's, enemy's or quest's description, and store copy inside the game",
    "sign": "a sign, a note, a letter or a book page in the world",
    "spoken": "a line of dialogue, a cutscene line or a bark",
}
DEFAULT_KIND = "help"
FAILED_EXIT_CODE = 1
USAGE_EXIT_CODE = 2

# Kinds where a short question is normal ("Sell the Iron Sword?"), so a short question and answer is not a snap.
QUESTION_KINDS = {"ui", "message"}

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
CAPITALS = re.compile(r"\b[A-Z]{2,}\b")


def whole_words(words: Iterable[str], message: str, plural: bool = False) -> list[Rule]:
    """One rule matching any of the words as whole words, ignoring case; no rule for an empty list, since an empty alternation matches everywhere."""
    alternatives = [r"\s+".join(re.escape(part) for part in word.split()) for word in words]
    if not alternatives:
        return []
    return [(re.compile(rf"\b(?:{'|'.join(alternatives)}){'s?' if plural else ''}\b", re.IGNORECASE), message)]


def naming_rules() -> list[Rule]:
    """The two naming lists above as rules; read at each check, so filling a list in is the only step."""
    rules = [rule for wrong, right in WRONG_NAMES for rule in whole_words([wrong], f'the game says "{right}", not "{wrong}" [p7]')]
    return rules + whole_words(DESIGN_WORDS, "design word in player text [p8]")


DASH_RULES: list[Rule] = [
    (re.compile("\u2014"), "em dash [p27]"),
    # an en dash is a range only between two digits
    (re.compile(r"(?<!\d)\u2013|\u2013(?!\d)"), "en dash used as a dash [p27]"),
]


def fail_rules() -> list[Rule]:
    """The dashes and the banned terms; read at each check, like the naming rules."""
    return DASH_RULES + whole_words(BANNED_TERMS, "a banned name or term: the game must not use it", plural=True)


SHAPE_RULES: list[Rule] = [
    # The call-and-negation family [p10].
    (re.compile(r"(?<=[.!?])\s+[A-Z][^.!?]{0,40}?(?:\bnot|\bcannot|n't|\bnever)[.!](?=\s|$)"),
     "call and negation: a short sentence that negates the one before [p10]"),
    (re.compile(r"\bBut\b[^.!?]{2,60}\?\s+\S"), 'call and negation: the "But X? X is Y." pivot [p10]'),
    (re.compile(r"(?:^|(?<=[.!?]\s))(?:Not|Only|Just|No)\s(?:[^\s.!?:]+\s){0,4}[^\s.!?:]+\.(?=\s|$)"),
     'call and negation: a clipped "Not X." / "Only Y." sentence [p10]'),
    (re.compile(r"\b(\w{3,}) the \w+, \w+ \1 the \w+|\b\w+ for the \w+, \w+ for the \w+", re.IGNORECASE), "mirrored pair [p10]"),
    # Pauses and punches [p11].
    (re.compile(r"\w(?:\.\.\.|\u2026)\s*\S+(?:\s+\S+){0,3}\s*$"), "dramatic ellipsis before the last words [p11]"),
    (re.compile(r"^\s*(?:\.\.\.|\u2026)\w"), "a reply that opens on a beat (...) [p11]"),
    (re.compile(r"\w(?:\.\.\.|\u2026)$"), "trailing ellipsis for mood [p11]"),
    # General craft.
    (re.compile(r"\b(?:here's the (?:deal|thing)|let me tell you|to be honest|I'll be honest|fun fact|pro tip|just so you know)\b", re.IGNORECASE),
     "announcing before saying [p19]"),
    (re.compile(r"\bnot (?:just |only )?[^.;:!?]{1,40}?\bbut\b", re.IGNORECASE), "negative parallel (not X but Y) [p16]"),
    # "like" the verb ("We'd like a table") is not a simile.
    (re.compile(r"(?<!'d )(?<!would )(?<!I )(?<!we )(?<!you )(?<!they )\blike (?:a|an|the)\b|\bas \w+ as (?:a|an|the)\b", re.IGNORECASE),
     "simile [p18]"),
    (re.compile(r"(?:^|(?<=[.!?]\s))[A-Z][a-z]+ and (?:a little )?[a-z]+[.,]"), "two-adjective epigram [p15]"),
    (re.compile(r"\b(?:no one|nobody|none|never|nothing)\b[^.;:!?]{2,50}?(?:,\s*and|\band)\s+(?:no one|nobody|none|never|nothing|not)\b", re.IGNORECASE),
     "doubled clause [p22]"),
    (re.compile(r"\b[a-z]+, [a-z]+, and(?:\.\.\.)? (?:also )?[a-z]+\b", re.IGNORECASE), "rule of three [p17]"),
    (re.compile(r"\b\w*([a-z])\1\1\w*\b"), "stretched word [p26]"),
    (re.compile(r"\b(?:bigger boat|step 3: profit|dangerous to go alone)\b|\?\?\?", re.IGNORECASE), "meme or reference joke [p29]"),
    (re.compile(r"\b[A-Za-z]+(?: [a-z]+)? \d+, [a-z]+(?: [a-z]+)? \d+\b"), "inventory list of things and numbers [p32]"),
]

CLARITY_RULES: list[Rule] = [
    (re.compile(r"\b(?:pricey|cheap|expensive|costs? extra)\b", re.IGNORECASE), "a cost without the number [p2]"),
    (re.compile(r"\b(?:a few|some|several|a handful of|a bit of|a little|a lot of|lots of|plenty of)\s+"
                r"(?:coins?|gold|silver|gems?|money|cash|credits?)\b", re.IGNORECASE),
     "a cost without the number [p2]"),
    (re.compile(r"\b(?:sometimes|somehow|a while|things|stuff)\b", re.IGNORECASE), "vague amount, time or thing [p3]"),
]


class Report:
    def __init__(self) -> None:
        self.texts = 0
        self.fails = 0
        self.warns = 0

    def fail(self, where: str, message: str, text: str) -> None:
        self.fails += 1
        self._print("FAIL", where, message, text)

    def warn(self, where: str, message: str, text: str) -> None:
        self.warns += 1
        self._print("WARN", where, message, text)

    @staticmethod
    def _print(level: str, where: str, message: str, text: str) -> None:
        print(f"{where}: {level}: {message}  | {' '.join(text.split())[:110]}")


def sentences(text: str) -> list[str]:
    return [sentence.strip() for sentence in SENTENCE_SPLIT.split(text.strip()) if sentence.strip()]


def is_label(text: str) -> bool:
    """A name or a button: a few words and no sentence punctuation."""
    return len(text.split()) <= 4 and not re.search(r"[.!?]", text)


def check_text(text: str, kind: str, where: str, report: Report) -> None:
    """Every check on one text of a known kind."""
    report.texts += 1
    for pattern, message in fail_rules():
        if pattern.search(text):
            report.fail(where, message, text)
    naming = naming_rules()
    if kind == "ui" and is_label(text):
        for pattern, message in naming:
            if pattern.search(text):
                report.warn(where, message, text)
        return
    for pattern, message in [*SHAPE_RULES, *naming, *CLARITY_RULES]:
        if pattern.search(text):
            report.warn(where, message, text)
    parts = sentences(text)
    if kind not in QUESTION_KINDS:
        # Question-and-snap: a short question answered by a fragment.
        for question, answer in zip(parts, parts[1:]):
            if question.endswith("?") and len(question.split()) <= 6 and len(answer.split()) <= 5 and not answer.endswith("?"):
                report.warn(where, "call and negation: a short question answered by a fragment [p10]", f"{question} {answer}")
    if text.count("!") > 1:
        report.warn(where, f"{text.count('!')} exclamations in one text [p12]", text)
    shouts = [word for word in CAPITALS.findall(text) if word not in CAPITALS_ALLOWED]
    if shouts and re.search(r"\b[a-z]{3,}\b", text):
        report.warn(where, f"shouting in caps ({', '.join(shouts)}) [p26]", text)
    if len(parts) >= 3:
        tiny = [part for part in parts if len(part.split()) <= 2 and re.search(r"[A-Za-z]{3,}", part)]
        if len(tiny) >= 2:
            report.warn(where, f"{len(tiny)} one-or-two-word sentences (telegram) [p13]", "; ".join(tiny))
    limit = MAX_LENGTH.get(kind)
    if limit and len(text) > limit:
        report.warn(where, f"{len(text)} characters, over {limit} for a {kind} text", text)


def read_source(name: str) -> tuple[str, str]:
    """The name to report and the text of one input; the name "-" means stdin."""
    if name == "-":
        return "stdin", sys.stdin.buffer.read().decode("utf-8-sig", errors="replace")
    return name, Path(name).read_text(encoding="utf-8-sig", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    width = max(map(len, KINDS))
    kinds = "\n".join(f"  {kind:<{width}}  {what}" for kind, what in KINDS.items())
    parser = argparse.ArgumentParser(
        prog="check_text.py",
        description="Mechanical checks for a game's player-facing text. FAIL lines exit 1 (an em dash, an en dash used as a dash, "
                    "a banned name or term); WARN lines are for a person to judge, and tags like [p10] point at references/patterns.md.",
        epilog=f"kinds:\n{kinds}\n\nexit codes: 0 clean or warnings only, 1 a FAIL line, 2 a usage error (no input counts).",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("inputs", nargs="*", metavar="FILE", help='a file with one text per line; "-" reads a draft from stdin')
    parser.add_argument("--kind", choices=list(KINDS), default=DEFAULT_KIND, help="the kind of text the inputs hold (default: %(default)s)")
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
        print(f"check_text.py: cannot read {error.filename}: {error.strerror}", file=sys.stderr)
        return USAGE_EXIT_CODE
    report = Report()
    for name, text in sources:
        for number, line in enumerate(text.splitlines(), 1):
            if line.strip():
                check_text(line.strip(), args.kind, f"{name}:{number}", report)
    print(f"{report.texts} {'text' if report.texts == 1 else 'texts'}, {report.fails} fail, {report.warns} warn")
    return FAILED_EXIT_CODE if report.fails else 0


if __name__ == "__main__":
    # the text being checked can hold characters the console's code page cannot encode
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors="replace")
    sys.exit(main())
