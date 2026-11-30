"""Exercise the checker on clean notes and deliberate defects in its three contracts."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path('.github/check_research_notes.py')
FILES = ('README.md', 'cycle-01.md', 'research-map.md', 'sources.md',
         'LICENSE.md', 'transfer_gap.py', CHECKER)
SOLUTION = b'No solution is claimed.'


class ResearchNotesTest(unittest.TestCase):
    def run_checker(self, filename=None, change=None):
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            (fixture / CHECKER.parent).mkdir()
            for path in FILES:
                shutil.copyfile(ROOT / path, fixture / path)
            if filename:
                path = fixture / filename
                if change is None:
                    path.unlink()
                else:
                    original = path.read_bytes()
                    altered = change(original)
                    self.assertNotEqual(altered, original)
                    path.write_bytes(altered)
            return subprocess.run([sys.executable, '-B', str(fixture / CHECKER)], cwd=fixture,
                                  capture_output=True, text=True, encoding='utf-8', timeout=15)

    def assert_rejected(self, filename, change, message):
        run = self.run_checker(filename, change)
        self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
        self.assertIn(message, run.stderr)

    def test_clean_notes(self):
        run = self.run_checker()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('8 declared path mentions', run.stdout)

    def test_readme_opening_bytes_are_fixed(self):
        alterations = (
            ('comment before title', lambda text: b'<!-- before the title -->\n' + text),
            ('UTF-8 BOM', lambda text: b'\xef\xbb\xbf' + text),
            ('different line endings', lambda text: text.replace(b'\n', b'\r\n')),
            ('whitespace after disclosure', lambda text: text.replace(b'notes.**\n', b'notes.** \n', 1)),
            ('heading', lambda text: text.replace(b'**Research in progress', b'## **Research in progress', 1)),
            ('indent', lambda text: text.replace(b'**Research in progress', b'    **Research in progress', 1)),
        )
        for label, change in alterations:
            with self.subTest(label=label):
                self.assert_rejected('README.md', change, 'README opening bytes differ')

    def test_decorated_disclosures_change_opening_bytes(self):
        for label, replacement in (
            ('comment', b'<!-- No solution is claimed. -->'),
            ('strikethrough', b'~~No solution is claimed.~~'),
            ('deletion', b'<del>No solution is claimed.</del>'),
            ('hidden attribute', b'<span hidden>No solution is claimed.</span>'),
            ('hidden style', b'<span style="display:none">No solution is claimed.</span>'),
            ('closed details', b'<details>No solution is claimed.</details>'),
            ('inline code', b'`No solution is claimed.`'),
            ('separate paragraph', b'\n\nNo solution is claimed.\n\n'),
        ):
            with self.subTest(label=label):
                self.assert_rejected('README.md', lambda text: text.replace(SOLUTION, replacement, 1),
                                     'README opening bytes differ')

    def test_declared_target_must_exist(self):
        self.assert_rejected('sources.md', None, 'Declared target is missing: sources.md')

    def test_declared_target_must_be_mentioned_on_each_page(self):
        self.assert_rejected('cycle-01.md', lambda text: text.replace(b'(research-map.md)', b'(README.md)'),
                             'Expected path mention in cycle-01.md: research-map.md')

    def test_link_syntax_is_outside_the_contract(self):
        run = self.run_checker('cycle-01.md', lambda text: text.replace(
            b'[Problem and sources](research-map.md)', b'Problem and sources use research-map.md.'))
        self.assertEqual(run.returncode, 0, run.stderr)

    def test_reported_numbers_must_match(self):
        self.assert_rejected('cycle-01.md', lambda text: text.replace(b'6561/65536', b'6560/65536'),
                             'Cycle 1 reported numbers differ')

    def test_calculation_output_must_match(self):
        self.assert_rejected('transfer_gap.py', lambda text: text + b'\nprint("unexpected output")\n',
                             'Physical-gap bounds differ')

    def test_printed_header_threshold_must_match(self):
        self.assert_rejected('transfer_gap.py', lambda text: text.replace(
            b'fast(t=4) < 1/16 < slow(t=4)', b'fast(t=4) < 1/17 < slow(t=4)', 1),
            'Cycle 1 output header differs')


if __name__ == '__main__':
    unittest.main(verbosity=2)
