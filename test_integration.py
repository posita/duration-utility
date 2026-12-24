import unittest
from itertools import product

from format_duration import format_duration
from parse_duration import parse_duration


class DurationIntegrationTests(unittest.TestCase):
    def test_round_trip(self):
        values = {0, 65, 5400, 788645, 2**64 + 1, 10**5000 + 61}
        for unit in (1, 60, 3600, 86400, 604800):
            values.update((unit - 1, unit, unit + 1))

        values.update({-value for value in values})
        options = [{}]
        for style, unit in product(("compact", "long"), ("w", "d", "h", "m", "s")):
            options.append({"style": style, "largest_unit": unit})

        for seconds, config in product(sorted(values), options):
            text = format_duration(seconds, **config)
            with self.subTest(text=text, **config):
                self.assertEqual(parse_duration(text), seconds)

    def test_normalize_configured_output(self):
        text = format_duration(5400, style="long", largest_unit="minutes")
        self.assertEqual(text, "90 minutes")
        self.assertEqual(format_duration(parse_duration(text)), "1h30m")

    def test_normalization(self):
        cases = {
            "90m": "1h30m",
            "30m 1h": "1h30m",
            "1h 1h": "2h",
            "1.5 hours": "1h30m",
            "7days": "1w",
            "1week 24hours": "1w1d",
            "- 1H 30mins": "-1h30m",
            "0.4s 0.4s": "1s",
            "-2.5s": "-3s",
            "-0.1s": "0s",
            "59.5s": "1m",
            "-6d23h59m59.5s": "-1w",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                normalized = format_duration(parse_duration(text))
                self.assertEqual(normalized, expected)
                self.assertEqual(format_duration(parse_duration(normalized)), normalized)
