import unittest

from errors import DurationError
from parse_duration import parse_duration


class ParseDurationTests(unittest.TestCase):
    def test_accepted_terms(self):
        cases = [
            (0, ("0s", "-0s", "-0.1s")),
            (1, ("1s",)),
            (60, ("1min",)),
            (3600, ("1hr", "1 hours", "1.h", "1\u00a0h")),
            (86400, ("1day",)),
            (604800, ("1wk",)),
            (5400, ("1h 30m", "1h30m", "1H 30m", "1 H30 M")),
            (5400, ("  1h 30m  ", "\t1h\n30m", "\r+\v1\fh\u200330m\t")),
            (9000, ("2hrs 30mins",)),
            (788400, ("1week2days3hours",)),
            (7200, ("2 hour", "1h 1h", "1h60m")),
            (5400, ("90m", "30m 1h", "+1.5h", "01.50h")),
            (-5400, ("-1h30m", "- 1h30m")),
            (1800, (".5h",)),
        ]
        for expected, examples in cases:
            for text in examples:
                with self.subTest(text=text):
                    result = parse_duration(text)
                    self.assertIs(type(result), int)
                    self.assertEqual(result, expected)

    def test_units(self):
        for seconds, names in (
            (604800, "w wk wks week weeks"),
            (86400, "d day days"),
            (3600, "h hr hrs hour hours"),
            (60, "m min mins minute minutes"),
            (1, "s sec secs second seconds"),
        ):
            for name in names.split():
                with self.subTest(name=name):
                    self.assertEqual(parse_duration("1" + name), seconds)
                    self.assertEqual(parse_duration("2" + name.title()), 2 * seconds)

    def test_unit_names_ignore_ascii_case(self):
        self.assertEqual(parse_duration("1wEeK"), 604800)

    def test_unit_names_reject_non_ascii_letters(self):
        with self.assertRaises(DurationError):
            parse_duration("1wee\N{KELVIN SIGN}")

    def test_decimal_point_after_unit_starts_next_quantity(self):
        self.assertEqual(parse_duration("1h.5m"), 3630)

    def test_reject_period_after_unit_without_valid_quantity(self):
        for text in ("1h.", "1h.m", "1h. 5m"):
            with self.subTest(text=text), self.assertRaises(DurationError):
                parse_duration(text)

    def test_round_once_after_adding(self):
        for text, expected in (
            ("0.4s 0.4s", 1),
            ("0.004m0.26s", 1),
            ("0.5s", 1),
            ("2.5s", 3),
            ("0.49999999999999999s", 0),
            ("0.50000000000000001s", 1),
        ):
            with self.subTest(text=text):
                self.assertEqual(parse_duration(text), expected)
                self.assertEqual(parse_duration("-" + text), -expected)

    def test_large_quantities_and_precision(self):
        self.assertEqual(parse_duration("1" + "0" * 5000 + "s"), 10**5000)
        below_half = "0.4" + "9" * 5000 + "s"
        self.assertEqual(parse_duration(below_half), 0)
        self.assertEqual(parse_duration(below_half + "0." + "0" * 5000 + "1s"), 1)

    def test_invalid_strings(self):
        self.assertTrue(issubclass(DurationError, ValueError))
        for text in (
            "", "   ", "\t\n", "90", "0", "1h 30", "h", "hours", "1h m",
            "+", "-", "--1h", "+-1h", "1h-30m", "1h+30m", "-1h-30m",
            ".s", "1.2.3h", "1..h", "1e3s", "1_000s", "1/2h",
            "１２３s", "١٢٣s", "1month", "1year", "1ms", "2hrs.",
            "1h, 30m", "1:30", "1 0h", "1 ho ur", "1h garbage", "garbage 1h",
        ):
            with self.subTest(text=text), self.assertRaises(DurationError):
                parse_duration(text)

    def test_wrong_types(self):
        for value in (None, 1, 0.5, True, False, b"1s"):
            with self.subTest(value=value), self.assertRaises(TypeError):
                parse_duration(value)
