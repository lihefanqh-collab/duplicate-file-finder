import tempfile
import unittest
from pathlib import Path
from duplicate_finder import scan

class Tests(unittest.TestCase):
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            for name, value in [('a', b'abc'), ('b', b'abc'), ('c', b'xyz')]:
                (p/name).write_bytes(value)
            r = scan(p)
            self.assertEqual(len(r['groups']), 1)
            self.assertEqual(r['potential_savings'], 3)
            self.assertEqual(len(list(p.iterdir())), 3)
            self.assertEqual(scan(p, 4)['groups'], [])
    def test_empty(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(scan(d)['groups'], [])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            scan('/nonexistent-duplicate-finder-test')
