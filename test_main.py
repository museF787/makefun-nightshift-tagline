#!/usr/bin/env python3
"""Tests for main.py tagline validation and output generation."""

import tempfile
import unittest
from pathlib import Path

import main


class TestTaglineEntry(unittest.TestCase):
    def test_accepts_the_line(self) -> None:
        main.validate_tagline(main.TAGLINE)
        self.assertEqual(main.count_words(main.TAGLINE), 12)
        self.assertLess(main.count_words(main.TAGLINE), 15)
        self.assertLessEqual(len(main.TAGLINE), 100)

    def test_count_words_helper(self) -> None:
        self.assertEqual(main.count_words("one two three"), 3)
        self.assertEqual(main.count_words("  spaced   out  "), 2)
        self.assertEqual(main.count_words(""), 0)

    def test_rejects_empty_and_whitespace(self) -> None:
        for bad in ("", "   ", "\t"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate_tagline(bad)

    def test_rejects_fifteen_words(self) -> None:
        fifteen_words = " ".join(f"w{i}" for i in range(15))
        self.assertEqual(main.count_words(fifteen_words), 15)
        self.assertLessEqual(len(fifteen_words), 100)
        with self.assertRaises(ValueError):
            main.validate_tagline(fifteen_words)

    def test_rejects_over_100_characters(self) -> None:
        over_100 = "a" * 101
        self.assertEqual(len(over_100), 101)
        with self.assertRaises(ValueError):
            main.validate_tagline(over_100)

    def test_rejects_multiline_strings(self) -> None:
        for bad in (
            "first line\nsecond line",
            "first line\rsecond line",
            "trailing newline\n",
            "unicode\u2028separator",
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate_tagline(bad)

    def test_main_writes_exact_expected_bytes(self) -> None:
        expected = (main.TAGLINE + "\n").encode("utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "output" / "entry.txt"
            written = main.main(output_path=out_path)
            self.assertEqual(written, out_path)
            self.assertEqual(out_path.read_bytes(), expected)

        # Also verify default /output/entry.txt produced by running main()
        main.main()
        self.assertEqual(main.OUTPUT_PATH.read_bytes(), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
