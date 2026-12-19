import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GeoFilesTest(unittest.TestCase):
    def test_generated_geo_files_are_current(self):
        r = subprocess.run([sys.executable, "-I", str(ROOT / "tools/geo/build_geo.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
