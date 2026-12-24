import unittest

from errors import DurationError
from format_duration import format_duration


class FormatDurationTests(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(format_duration(0), "0s")

    def test_units_and_boundaries(self):
        cases = {
            1: "1s",
            2: "2s",
            59: "59s",
            60: "1m",
            61: "1m1s",
            65: "1m5s",
            3599: "59m59s",
            3600: "1h",
            3601: "1h1s",
            5400: "1h30m",
            86399: "23h59m59s",
            86400: "1d",
            86401: "1d1s",
            604799: "6d23h59m59s",
            604800: "1w",
            604801: "1w1s",
            691200: "1w1d",
            788645: "1w2d3h4m5s",
        }
        for seconds, text in cases.items():
            with self.subTest(seconds=seconds):
                self.assertEqual(format_duration(seconds), text)
                self.assertEqual(format_duration(-seconds), "-" + text)

    def test_large_week_count(self):
        seconds = 10**5000 * 604800 + 61
        text = "1" + "0" * 5000 + "w1m1s"
        self.assertEqual(format_duration(seconds), text)
        self.assertEqual(format_duration(-seconds), "-" + text)

    def test_wrong_types(self):
        for value in ("60", 60.0, None, True, False):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    format_duration(value)

    def test_explicit_defaults(self):
        self.assertEqual(
            format_duration(788645, style="compact", largest_unit="week"),
            "1w2d3h4m5s",
        )

    def test_long_style(self):
        cases = {
            0: "0 seconds",
            1: "1 second",
            5400: "1 hour 30 minutes",
            172801: "2 days 1 second",
            -788645: "-1 week 2 days 3 hours 4 minutes 5 seconds",
            2 * 604800 + 90060: "2 weeks 1 day 1 hour 1 minute",
        }
        for seconds, text in cases.items():
            with self.subTest(seconds=seconds):
                self.assertEqual(format_duration(seconds, style="long"), text)

    def test_largest_unit_aliases(self):
        cases = {
            "w wk wks week weeks": "1w",
            "d day days": "7d",
            "h hr hrs hour hours": "168h",
            "m min mins minute minutes": "10080m",
            "s sec secs second seconds": "604800s",
        }
        for names, text in cases.items():
            for name in names.split():
                with self.subTest(name=name):
                    self.assertEqual(format_duration(604800, largest_unit=name), text)

    def test_largest_unit_and_style(self):
        cases = [
            (0, "d", "0s", "0 seconds"),
            (90, "hour", "1m30s", "1 minute 30 seconds"),
            (5400, "min", "90m", "90 minutes"),
            (5401, "MiNs", "90m1s", "90 minutes 1 second"),
            (172801, "HRS", "48h1s", "48 hours 1 second"),
            (-60, "second", "-60s", "-60 seconds"),
        ]
        for seconds, unit, compact, long in cases:
            with self.subTest(seconds=seconds, unit=unit):
                self.assertEqual(format_duration(seconds, largest_unit=unit), compact)
                self.assertEqual(
                    format_duration(seconds, style="long", largest_unit=unit), long
                )

    def test_large_count_in_long_style(self):
        self.assertEqual(
            format_duration(10**5000, style="long", largest_unit="second"),
            "1" + "0" * 5000 + " seconds",
        )

    def test_keyword_only_options(self):
        with self.assertRaises(TypeError):
            format_duration(60, "long")
        with self.assertRaises(TypeError):
            format_duration(60, "long", "minute")

    def test_option_types(self):
        for option in ("style", "largest_unit"):
            for value in (None, True, 60):
                with self.subTest(option=option, value=value):
                    with self.assertRaises(TypeError):
                        format_duration(0, **{option: value})

    def test_invalid_options(self):
        cases = {
            "style": ("LONG", " long ", "verbose", ""),
            "largest_unit": ("", " minute ", "1m", "weeK", "month"),
        }
        for option, values in cases.items():
            for value in values:
                with self.subTest(option=option, value=value):
                    with self.assertRaises(DurationError):
                        format_duration(0, **{option: value})
