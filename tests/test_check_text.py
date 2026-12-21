"""Run from the repo's root: python -m unittest discover tests"""
import contextlib
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "writing-game-text" / "scripts" / "check_text.py"

EM_DASH = "\u2014"
EN_DASH = "\u2013"


def run(text: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), *(args or ("-",))], input=text, capture_output=True,
                          text=True, encoding="utf-8")


def load_checker():
    """The script as a module, so a test can fill its lists; no __pycache__ is written beside it."""
    spec = importlib.util.spec_from_file_location("check_text", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    dont_write = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = dont_write
    return module


checker = load_checker()


def run_in_process(text: str, kind: str = "help") -> tuple[int, str]:
    """Run main() on a file holding the text, with whatever lists the test has patched in."""
    with tempfile.TemporaryDirectory() as folder:
        draft = Path(folder) / "draft.txt"
        draft.write_text(text, encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = checker.main(["--kind", kind, str(draft)])
    return code, output.getvalue()


class CheckText(unittest.TestCase):
    def test_plain_text_passes_clean(self) -> None:
        result = run("Restores 50 HP.\nYou can rest here once the enemies are gone.\n")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("2 texts, 0 fail, 0 warn", result.stdout)

    def test_dashes_fail(self) -> None:
        for text in (f"The gate {EM_DASH} it opens.", f"The gate {EN_DASH} it opens.", f"Gate{EN_DASH}open."):
            with self.subTest(text):
                result = run(text)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("[p27]", result.stdout)

    def test_an_en_dash_between_digits_is_a_range(self) -> None:
        self.assertEqual(run(f"Deals 4{EN_DASH}6 damage.").returncode, 0)

    def test_warnings_alone_exit_0(self) -> None:
        result = run("Pricey, but worth it.")
        self.assertEqual(result.returncode, 0)
        self.assertIn("1 warn", result.stdout)

    def test_usage_errors_exit_2(self) -> None:
        self.assertEqual(run("", "no-such-file.txt").returncode, 2)
        self.assertEqual(run("", "--kind", "poem", "-").returncode, 2)
        self.assertEqual(subprocess.run([sys.executable, str(SCRIPT)], capture_output=True).returncode, 2)

    def test_each_kind_warns_over_its_length_and_not_at_it(self) -> None:
        for kind, limit in checker.MAX_LENGTH.items():
            with self.subTest(kind):
                at_limit = "a" * (limit - 1) + "."
                over = "a" * limit + "."
                self.assertNotIn("characters, over", run(at_limit, "--kind", kind, "-").stdout)
                self.assertIn(f"{limit + 1} characters, over {limit} for a {kind} text", run(over, "--kind", kind, "-").stdout)

    def test_every_kind_but_ui_has_a_length(self) -> None:
        self.assertEqual(set(checker.MAX_LENGTH), set(checker.KINDS) - {"ui"})

    def test_ui_has_no_length_limit(self) -> None:
        self.assertNotIn("characters, over", run("a" * 400 + ".", "--kind", "ui", "-").stdout)

    def test_a_short_ui_label_skips_the_shape_checks(self) -> None:
        self.assertIn("0 warn", run("Pro tip stuff", "--kind", "ui", "-").stdout)
        self.assertIn("[p19]", run("Pro tip stuff", "--kind", "help", "-").stdout)

    def test_patterns_are_tagged(self) -> None:
        cases = {
            "The key opens the chest. The sword does not.": "[p10]",
            "Want it open? Pull it.": "[p10]",
            "I found... nothing.": "[p11]",
            "Welcome to my shop! Take a look around!": "[p12]",
            "Door. Locked. Needs a key.": "[p13]",
            "Not just a key, but a way forward.": "[p16]",
            "Hits like a hammer.": "[p18]",
            "Sells potions for a few coins. Pricey, but worth it.": "[p2]",
            "Sells a heart for a few coins.": "[p2]",
            "Costs some gold.": "[p2]",
            "Worth a lot of credits.": "[p2]",
            "Sometimes drops something.": "[p3]",
            "This is SO useful.": "[p26]",
            "Potions 3, ethers 2, keys 1.": "[p32]",
        }
        for text, tag in cases.items():
            with self.subTest(text):
                self.assertIn(tag, run(text, "--kind", "description", "-").stdout)

    def test_a_short_question_is_fine_in_a_message(self) -> None:
        self.assertNotIn("[p10]", run("Sell it? You get 40.", "--kind", "message", "-").stdout)
        self.assertIn("[p10]", run("Sell it? You get 40.", "--kind", "spoken", "-").stdout)

    def test_stat_abbreviations_are_not_shouting(self) -> None:
        self.assertNotIn("[p26]", run("Restores 50 HP and 20 MP.").stdout)

    def test_the_game_lists_ship_empty(self) -> None:
        self.assertEqual(checker.WRONG_NAMES, [])
        self.assertEqual(checker.DESIGN_WORDS, [])
        self.assertEqual(checker.BANNED_TERMS, [])

    def test_a_banned_term_fails_once_listed(self) -> None:
        text = "Trade your glimmers here."
        self.assertEqual(run_in_process(text)[0], 0)
        with mock.patch.object(checker, "BANNED_TERMS", ["glimmer", "Star Blade"]):
            code, output = run_in_process(text + "\nThe star  blade rests here.\n")
        self.assertEqual(code, 1, output)
        self.assertIn("2 fail", output)

    def test_a_wrong_name_warns_once_listed(self) -> None:
        with mock.patch.object(checker, "WRONG_NAMES", [("gold", "coins")]):
            code, output = run_in_process("Costs 10 gold.\nGold\n", kind="ui")
        self.assertEqual(code, 0)
        self.assertIn('the game says "coins", not "gold" [p7]', output)
        self.assertIn("2 warn", output)

    def test_a_design_word_warns_once_listed(self) -> None:
        with mock.patch.object(checker, "DESIGN_WORDS", ["tick", "hitbox"]):
            code, output = run_in_process("Burns whatever is in its hitbox.")
        self.assertEqual(code, 0)
        self.assertIn("design word in player text [p8]", output)

    def test_a_file_is_read_and_its_line_named(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            draft = Path(folder) / "lines.txt"
            draft.write_text("Restores 50 HP.\n\nI found... nothing.\n", encoding="utf-8")
            result = run("", "--kind", "spoken", str(draft))
        self.assertIn("lines.txt:3: WARN", result.stdout)
        self.assertIn("2 texts", result.stdout)


if __name__ == "__main__":
    unittest.main()
