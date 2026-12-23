import unittest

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
