"""Check this release branch's disclosures, links and reported calculation."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DISCLOSURES = (
    'Research in progress by AI agents for The Million Dollar AI Studio Ltd.',
    'No solution is claimed.',
    'No human mathematician has reviewed these research notes.',
)
LINK = re.compile(r'\]\((<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\)')
REFERENCE = re.compile(r'^\s*\[[^]]+\]:\s*(<[^>]+>|\S+)', re.MULTILINE)
HTML_LINK = re.compile(r'''\b(?:href|src)=["']([^"']+)["']''', re.IGNORECASE)
HEADING = re.compile(r'^#{1,6}\s+(.+?)\s*#*\s*$', re.MULTILINE)
BOUND_ROWS = (
    '2 | [1/2, 2/3] | yes',
    '4 | [1/4, 4/15] | yes',
    '8 | [1/8, 8/63] | yes',
    '16 | [1/16, 16/255] | yes',
    '32 | [1/32, 32/1023] | yes',
)
SCRIPT_SUFFIXES = {'.py', '.lean', '.sh', '.ps1', '.js', '.mjs', '.ts', '.bat', '.cmd'}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def heading_ids(markdown):
    ids = set()
    for heading in HEADING.findall(markdown):
        slug = re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-')
        unique = slug
        count = 1
        while unique in ids:
            unique = f'{slug}-{count}'
            count += 1
        ids.add(unique)
    return ids


def check_links(markdown):
    count = 0
    for page, contents in markdown.items():
        destinations = LINK.findall(contents) + REFERENCE.findall(contents) + HTML_LINK.findall(contents)
        for destination in destinations:
            url = urlsplit(destination.removeprefix('<').removesuffix('>'))
            if url.scheme or url.netloc or url.path.startswith('/'):
                continue
            target = (page.parent / unquote(url.path)).resolve() if url.path else page
            require(target.is_relative_to(ROOT) and target.exists(),
                    f'Broken relative link in {page.relative_to(ROOT)}: {destination}')
            if url.fragment and target.suffix.lower() == '.md':
                require(unquote(url.fragment) in heading_ids(markdown[target]),
                        f'Broken relative anchor in {page.relative_to(ROOT)}: {destination}')
            count += 1
    return count


def check_calculations(paths, report):
    scripts = {path for path in paths if path.suffix.lower() in SCRIPT_SUFFIXES}
    scripts.discard(Path(__file__).resolve())
    require(scripts == {ROOT / 'transfer_gap.py'}, 'Script inventory and reproduction checks differ')
    result = subprocess.run([sys.executable, '-B', 'transfer_gap.py'], cwd=ROOT,
                            capture_output=True, text=True, timeout=30)
    require(result.returncode == 0, f'transfer_gap.py failed: {result.stderr.strip()}')
    lines = result.stdout.splitlines()
    require([line.strip() for line in lines[1:-2]] == list(BOUND_ROWS),
            'Physical-gap bounds differ from the checked reference values')
    require(lines[-2:] == [
        'Matched pair at n=2, t=4: 1/256 < 1/16 < 6561/65536.',
        'All exact controls passed. The proposed continuum-gap inference failed.',
    ], 'Transfer output differs from the reported example or control')
    require(re.search(r'^\| Mode \$`e_1`\$ \| \$`1/256`\$ \| Below \|$', report, re.MULTILINE)
            and re.search(r'^\| Mode \$`e_2`\$ \| \$`6561/65536`\$ \| Above \|$', report, re.MULTILINE),
            'Cycle 1 reported numbers differ from the checked example')


def main():
    paths = {path.resolve() for path in ROOT.rglob('*') if path.is_file() and '.git' not in path.parts}
    markdown = {path: path.read_text(encoding='utf-8') for path in paths if path.suffix.lower() == '.md'}
    opening = markdown[ROOT / 'README.md'].split('\n## ', 1)[0]
    for disclosure in DISCLOSURES:
        require(disclosure in opening, f'Missing README disclosure: {disclosure}')
    count = check_links(markdown)
    check_calculations(paths, markdown[ROOT / 'cycle-01.md'])
    print(f'Checked 3 README disclosures, {count} relative Markdown links and the exact Cycle 1 script.')


if __name__ == '__main__':
    main()
