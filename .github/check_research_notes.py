# Checks exact README opening bytes, declared file targets and path mentions,
# and agreement between the Cycle 1 script and reported values. It does not
# check link syntax, anchors or rendered output. Check those signed out on GitHub.

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README_OPENING = (
    '# Yang–Mills mass gap research notes\n\n'
    'The Yang–Mills Millennium Prize problem asks whether a nontrivial four-dimensional quantum '
    'gauge theory exists for every compact simple gauge group and whether its Hamiltonian has a '
    'positive energy threshold above the vacuum.\n\n'
    '**Research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is '
    'claimed. No human mathematician has reviewed these research notes.**\n\n'
).encode('utf-8')
DECLARED_TARGETS = {
    'README.md': ('research-map.md', 'sources.md', 'cycle-01.md', 'transfer_gap.py', 'LICENSE.md'),
    'cycle-01.md': ('research-map.md',),
    'research-map.md': ('README.md', 'sources.md'),
}
OUTPUT_HEADER = 'n | physical-gap bounds | fast(t=4) < 1/16 < slow(t=4)'
BOUND_ROWS = (
    '2 | [1/2, 2/3] | yes',
    '4 | [1/4, 4/15] | yes',
    '8 | [1/8, 8/63] | yes',
    '16 | [1/16, 16/255] | yes',
    '32 | [1/32, 32/1023] | yes',
)
REPORT_ROWS = (
    '| Mode $`e_1`$ | $`1/256`$ | Below |',
    '| Mode $`e_2`$ | $`6561/65536`$ | Above |',
)
SCRIPT_SUFFIXES = {'.py', '.lean', '.sh', '.ps1', '.js', '.mjs', '.ts', '.bat', '.cmd'}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_declared_targets():
    for page, targets in DECLARED_TARGETS.items():
        contents = (ROOT / page).read_text(encoding='utf-8')
        for target in targets:
            require((ROOT / target).is_file(), f'Declared target is missing: {target}')
            require(target in contents, f'Expected path mention in {page}: {target}')
    return sum(map(len, DECLARED_TARGETS.values()))


def check_calculations():
    scripts = {path for path in ROOT.rglob('*') if path.is_file() and '.git' not in path.parts
               and path.suffix.lower() in SCRIPT_SUFFIXES}
    scripts -= {Path(__file__).resolve(), ROOT / '.github/test_check_research_notes.py'}
    require(scripts == {ROOT / 'transfer_gap.py'}, 'Script inventory and reproduction checks differ')
    result = subprocess.run([sys.executable, '-B', 'transfer_gap.py'], cwd=ROOT,
                            capture_output=True, text=True, timeout=30)
    require(result.returncode == 0, f'transfer_gap.py failed: {result.stderr.strip()}')
    lines = result.stdout.splitlines()
    require(lines[:1] == [OUTPUT_HEADER], 'Cycle 1 output header differs from the checked reference')
    require([line.strip() for line in lines[1:-2]] == list(BOUND_ROWS),
            'Physical-gap bounds differ from the checked reference values')
    require(lines[-2:] == [
        'Matched pair at n=2, t=4: 1/256 < 1/16 < 6561/65536.',
        'All exact controls passed. The proposed continuum-gap inference failed.',
    ], 'Transfer output differs from the reported example or control')
    report = (ROOT / 'cycle-01.md').read_text(encoding='utf-8').splitlines()
    require(all(row in report for row in REPORT_ROWS),
            'Cycle 1 reported numbers differ from the checked example')


def main():
    require((ROOT / 'README.md').read_bytes().startswith(README_OPENING),
            'README opening bytes differ from the fixed title and disclosure')
    count = check_declared_targets()
    check_calculations()
    print(f'Checked the fixed README opening, {count} declared path mentions and the exact Cycle 1 script.')


if __name__ == '__main__':
    main()
