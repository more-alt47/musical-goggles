import json
from pathlib import Path
import subprocess
import sys
import unittest


class AuditTest(unittest.TestCase):
    def test_artist_filter_and_duplicate_normalization(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.check_output(
            [sys.executable, "app.py", "sample.json", "--artist", "NORTH PIER"],
            cwd=root, text=True,
        )
        self.assertEqual(json.loads(result), {
            "tracks": 3, "artists": 1, "duration_seconds": 611,
            "possible_duplicates": [
                {"artist": "north pier", "album": "harbor sketches", "title": "low tide", "copies": 2},
            ],
        })
