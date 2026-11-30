"""Run the checker against clean and deliberately broken copies of the notes."""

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
SOLUTION = 'No solution is claimed.'


class ResearchNotesTest(unittest.TestCase):
    def run_checker(self, filename=None, original=None, replacement=None):
        with tempfile.TemporaryDirectory() as folder:
            fixture = Path(folder)
            (fixture / CHECKER.parent).mkdir()
            for path in FILES:
                shutil.copyfile(ROOT / path, fixture / path)
            if filename:
                path = fixture / filename
                text = path.read_text(encoding='utf-8')
                if original:
                    self.assertIn(original, text)
                    text = text.replace(original, replacement, 1)
                else:
                    text += '\n\n' + replacement + '\n'
                path.write_text(text, encoding='utf-8')
            return subprocess.run([sys.executable, '-B', str(fixture / CHECKER)], cwd=fixture,
                                  capture_output=True, text=True, encoding='utf-8', timeout=15)

    def test_clean_notes(self):
        run = self.run_checker()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('8 relative', run.stdout)

    def test_disclosure_must_be_visible_opening_prose(self):
        for label, replacement in (
            ('comment', '<!-- No solution is claimed. -->'),
            ('hidden attribute', '<span hidden>No solution is claimed.</span>'),
            ('hidden style', '<span style="display : none !important">No solution is claimed.</span>'),
            ('closed details', '<details> No solution is claimed. </details>'),
            ('attribute', '<img alt="No solution is claimed.">'),
            ('inline code', '`No solution is claimed.`'),
            ('fenced code', '\n\n```text\nNo solution is claimed.\n```\n\n'),
            ('separate paragraph', '\n\nNo solution is claimed.\n\n'),
        ):
            with self.subTest(label=label):
                run = self.run_checker('README.md', SOLUTION, replacement)
                self.assertEqual(run.returncode, 1, run.stdout)
                self.assertIn('Missing README disclosure', run.stderr)

    def test_relative_html_links(self):
        for label, markup, message in (
            ('spaced', '<a href = "missing-review-control-5c395a.md">Review control</a>', 'Broken relative link'),
            ('multiline unquoted', '<A HREF\n =\n missing.md>Review control</A>', 'Broken relative link'),
            ('src', '<img src = "missing.png">', 'Broken relative link'),
            ('anchor', '<a HREF = "README.md#missing">Review control</a>', 'Broken relative anchor'),
        ):
            with self.subTest(label=label):
                run = self.run_checker('README.md', replacement=markup)
                self.assertEqual(run.returncode, 1, run.stdout)
                self.assertIn(message, run.stderr)

    def test_heading_cannot_replace_disclosure_paragraph(self):
        run = self.run_checker('README.md', '**Research in progress', '# **Research in progress')
        self.assertEqual(run.returncode, 1, run.stdout)
        self.assertIn('Missing README disclosure', run.stderr)

    def test_links_to_existing_targets_and_hidden_examples(self):
        run = self.run_checker('README.md', replacement=(
            '<a href = "sources.md">Review control</a>\n'
            '<a href = README.md#status-on-30-november-2026>Read status</a>\n'
            '<!-- <a href="missing.md">Hidden example</a> -->\n'
            '```html\n<a href="missing.md">Code sample</a>\n```'
        ))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('10 relative', run.stdout)


if __name__ == '__main__':
    unittest.main(verbosity=2)
