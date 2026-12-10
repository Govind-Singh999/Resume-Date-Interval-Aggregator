import unittest
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from main import analyze


class UtilityTests(unittest.TestCase):
    def test_case_01(self):
        self.assertEqual(analyze({'intervals': [{'start': '2020-01', 'end': '2021-01'}, {'start': '2020-07', 'end': '2021-07'}]}), {'raw_months': 24, 'covered_months': 18, 'overlap_months': 6, 'merged_intervals': 1})
    def test_case_02(self):
        self.assertEqual(analyze({'intervals': []}), {'raw_months': 0, 'covered_months': 0, 'overlap_months': 0, 'merged_intervals': 0})
    def test_case_03(self):
        self.assertEqual(analyze({'intervals': [{'start': '2020-01', 'end': '2020-02'}, {'start': '2020-02', 'end': '2020-03'}]}), {'raw_months': 2, 'covered_months': 2, 'overlap_months': 0, 'merged_intervals': 1})
    def test_case_04(self):
        self.assertEqual(analyze({'intervals': [{'start': '2020-01', 'end': '2020-02'}, {'start': '2020-03', 'end': '2020-04'}]}), {'raw_months': 2, 'covered_months': 2, 'overlap_months': 0, 'merged_intervals': 2})
    def test_case_05(self):
        with self.assertRaises(ValueError):
            analyze({'intervals': [{'start': '2020-13', 'end': '2021-01'}]})
    def test_case_06(self):
        with self.assertRaises(ValueError):
            analyze({'intervals': [{'start': '2021-01', 'end': '2020-01'}]})
    def test_case_07(self):
        with self.assertRaises(ValueError):
            analyze({})
    def test_cli_demo(self):
        root = Path(__file__).resolve().parents[1]
        p = subprocess.run([sys.executable, '-B', str(root/'main.py'), str(root/'examples/input.json')], capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout), json.loads((root/'examples/output.json').read_text(encoding='utf-8')))

    def test_cli_bad_json(self):
        with TemporaryDirectory() as tmp:
            f = Path(tmp)/'bad.json'; f.write_text('{')
            p = subprocess.run([sys.executable, '-B', str(Path(__file__).resolve().parents[1]/'main.py'), str(f)], capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 2)

if __name__ == '__main__':
    unittest.main()
