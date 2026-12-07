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

    def test_exclude_directories(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / 'cache').mkdir()
            (p / 'a.txt').write_bytes(b'abc')
            (p / 'cache' / 'b.txt').write_bytes(b'abc')
            self.assertEqual(len(scan(p)['groups']), 1)
            self.assertEqual(scan(p, exclude_dirs=['cache'])['groups'], [])

    def test_negative_min_size(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                scan(d, -1)

    def test_hard_links(self):
        import os
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / 'a').write_bytes(b'abc')
            try:
                os.link(p / 'a', p / 'b')
            except (OSError, NotImplementedError):
                self.skipTest('Hard links unavailable')
            self.assertEqual(scan(p)['potential_savings'], 0)

    def test_cli_exclusion(self):
        import subprocess, sys, json
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / 'cache').mkdir()
            (p / 'a').write_bytes(b'abc')
            (p / 'cache' / 'b').write_bytes(b'abc')
            result = subprocess.run([sys.executable, '-m', 'duplicate_finder', d, '--exclude-dir', 'cache', '--json'], capture_output=True, text=True, check=True)
            self.assertEqual(json.loads(result.stdout)['groups'], [])
