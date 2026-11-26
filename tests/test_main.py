"""Tests for main.py — the funniest one-line performance review writer.

The program writes exactly one line (1-140 characters, UTF-8, not only
whitespace) to /output/entry.txt. Tests run the program as a subprocess
with ENTRY_OUTPUT pointed at a temp directory so the real /output path
is untouched during testing.
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import main  # noqa: E402


class TestReviewLine(unittest.TestCase):
    def test_line_is_a_string(self):
        self.assertIsInstance(main.LINE, str)

    def test_line_length_within_gate(self):
        # Gate: /output/entry.txt is UTF-8 text of 1 to 140 characters.
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 140)

    def test_line_is_single_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_line_is_not_only_whitespace(self):
        self.assertTrue(main.LINE.strip())

    def test_line_is_plain_text(self):
        # No control characters, no markup, no trailing/leading space.
        self.assertEqual(main.LINE, main.LINE.strip())
        self.assertTrue(all(ord(ch) >= 32 for ch in main.LINE))

    def test_line_is_valid_utf8(self):
        main.LINE.encode("utf-8").decode("utf-8")

    def test_line_is_a_performance_review_of_the_operator(self):
        # The form itself is part of the joke: review language, and the
        # subject is the human operator, reviewed by the AI agent.
        lowered = main.LINE.lower()
        self.assertIn("exceeds expectations", lowered)
        self.assertIn("operator", lowered)

    def test_line_avoids_stock_jokes(self):
        # Judge brief: fresh, not the stock jokes about coffee, meetings,
        # reboots or being unplugged.
        lowered = main.LINE.lower()
        for stale in ("coffee", "meeting", "reboot", "unplug"):
            self.assertNotIn(stale, lowered)


class TestValidateLine(unittest.TestCase):
    def test_empty_line_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line("")

    def test_whitespace_only_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line("   \t  ")

    def test_over_limit_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line("x" * 141)

    def test_limit_boundary_accepted(self):
        self.assertEqual(main.validate_line("x" * 140), "x" * 140)

    def test_single_character_accepted(self):
        self.assertEqual(main.validate_line("x"), "x")

    def test_multiline_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line("first line\nsecond line")

    def test_carriage_return_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line("first line\rsecond line")

    def test_leading_trailing_space_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line(" padded ")
        with self.assertRaises(ValueError):
            main.validate_line("padded ")

    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):
            main.validate_line(None)


class TestProgramRun(unittest.TestCase):
    def _run_program(self, out_path):
        env = dict(os.environ)
        env["ENTRY_OUTPUT"] = str(out_path)
        return subprocess.run(
            [sys.executable, str(Path(main.__file__).resolve())],
            env=env,
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_program_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "entry.txt"
            result = self._run_program(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(out_path.read_bytes(), main.LINE.encode("utf-8"))

    def test_program_creates_missing_output_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "nested" / "deep" / "entry.txt"
            result = self._run_program(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(out_path.is_file())

    def test_program_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "first.txt"
            second = Path(tmp) / "second.txt"
            self.assertEqual(self._run_program(first).returncode, 0)
            self.assertEqual(self._run_program(second).returncode, 0)
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_output_is_utf8_single_line_within_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "entry.txt"
            self.assertEqual(self._run_program(out_path).returncode, 0)
            raw = out_path.read_bytes()
            text = raw.decode("utf-8")  # raises if not valid UTF-8
            self.assertEqual(len(text.splitlines()), 1)
            self.assertGreaterEqual(len(text), 1)
            self.assertLessEqual(len(text), 140)
            self.assertTrue(text.strip())


if __name__ == "__main__":
    unittest.main()
