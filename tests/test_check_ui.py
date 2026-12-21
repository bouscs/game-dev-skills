"""Run from the repo's root: python -m unittest discover tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "designing-game-ui" / "scripts" / "check_ui.py"


def run(text: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(SCRIPT), *(args or ("-",))], input=text, capture_output=True,
                          text=True, encoding="utf-8")


class CheckUi(unittest.TestCase):
    def test_names_verbs_prompts_and_counts_pass(self) -> None:
        result = run("Crypt Key\nTry it\nA Accept\n240\n2 / 3\n×1.5\n")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("6 strings, 0 fail", result.stdout)

    def test_abbreviations_in_names_pass(self) -> None:
        self.assertEqual(run("Mrs. Plum\nCapt. Reyes\nDr. Vane\nLv. 12\nSt. Orrin\n").returncode, 0)

    def test_explanations_fail(self) -> None:
        for text in ("It goes out.", "Heavy: slows you", "Hold up to 3 at once", "Sword (broken)", "Rest, then save",
                     "Locked - buy oven", "Are you sure?", "Locked–oven", "No."):
            with self.subTest(text):
                self.assertEqual(run(text).returncode, 1)

    def test_a_clock_time_passes(self) -> None:
        self.assertEqual(run("12:30\n").returncode, 0)

    def test_a_hyphenated_name_passes(self) -> None:
        self.assertEqual(run("Half-moon Key").returncode, 0)

    def test_a_reason_keeps_a_string(self) -> None:
        result = run("Hold to skip now # a ring alone does not say hold")
        self.assertEqual(result.returncode, 0)
        self.assertIn("KEPT: a ring alone does not say hold", result.stdout)

    def test_an_empty_reason_does_not(self) -> None:
        self.assertEqual(run("Hold to skip now #").returncode, 1)

    def test_blank_and_comment_lines_are_skipped(self) -> None:
        self.assertIn("1 string, 0 fail", run("\n# the top bar\nOrders\n").stdout)

    def test_a_file_is_read_and_its_line_named(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            labels = Path(folder) / "labels.txt"
            labels.write_text("Orders\nIt goes out.\n", encoding="utf-8")
            result = run("", str(labels))
        self.assertEqual(result.returncode, 1)
        self.assertIn("labels.txt:2: FAIL", result.stdout)

    def test_usage_errors_exit_2(self) -> None:
        self.assertEqual(run("", "no-such-file.txt").returncode, 2)
        self.assertEqual(subprocess.run([sys.executable, str(SCRIPT)], capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
