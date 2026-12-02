"""date_preset / dyn_date match datePreset / dynDate in the JS client.

tests/fixtures/date_presets.json holds what the JS client returns for each preset on a few fixed dates (month ends, a
leap day, a Sunday, New Year's Eve). The parity harness can't cover these: the JS counts from new Date(), not a fixed
clock. Regenerate with: node tests/date_presets.js
"""
import datetime
import json
import unittest
from pathlib import Path

from sdc.util import date_preset

CASES = json.loads((Path(__file__).parent / 'fixtures' / 'date_presets.json').read_text())


class DatePreset(unittest.TestCase):
    def test_matches_js(self):
        for c in CASES:
            with self.subTest(today=c['today'], spec=c['spec']):
                self.assertEqual(date_preset(c['spec'], datetime.date(*c['today'])), c['want'])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            date_preset('fortnight')


if __name__ == '__main__':
    unittest.main()
