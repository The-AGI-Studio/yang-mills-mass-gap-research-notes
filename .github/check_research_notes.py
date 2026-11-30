"""Check this release branch's disclosures, links and reported calculation."""

import re
import subprocess
import sys
from html.parser import HTMLParser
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
INLINE_LINK = re.compile(r'(!?)\[([^\]\n]*)' + LINK.pattern)
REFERENCE_LINK = re.compile(r'(!?)\[([^\]\n]*)\]\[[^\]\n]*\]')
INLINE_CODE = re.compile(r'(`+)[^\n]*?\1')
COMMENT = re.compile(r'<!--.*?(?:-->|\Z)', re.DOTALL)
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
HIDDEN_STYLE = re.compile(
    r'(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*(?:hidden|collapse)|'
    r'opacity\s*:\s*0(?:\.0+)?|font-size\s*:\s*0(?:px|em|rem)?)\s*(?:!important\s*)?(?=;|$)',
    re.IGNORECASE,
)
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
BLOCK = set('address article aside blockquote div footer header main p section table'.split())
NON_PROSE = {'script', 'style', 'template', 'pre', 'code', *(f'h{level}' for level in range(1, 7))}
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


def rendered_markdown(markdown):
    """Remove source examples and comments before checking their enclosing page."""
    visible = []
    fence = None
    for line in COMMENT.sub(lambda match: '\n' * match[0].count('\n'), markdown).splitlines():
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
            visible.append('')
        else:
            visible.append(INLINE_CODE.sub('', line))
    return '\n'.join(visible)


class PageHTML(HTMLParser):
    def __init__(self, contents):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.text = []
        self.links = []
        self.feed(contents)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        hidden = (tag in NON_PROSE or (tag == 'details' and 'open' not in values)
                  or 'hidden' in values or (values.get('aria-hidden') or '').strip().lower() == 'true'
                  or HIDDEN_STYLE.search(values.get('style') or ''))
        self.links.extend(value for name, value in attrs if name in ('href', 'src') and value is not None)
        if tag in BLOCK or tag == 'details':
            self.handle_data('\n\n')
        elif tag == 'br':
            self.handle_data(' ')
        if tag not in VOID:
            self.stack.append((tag, hidden))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break
        if tag in BLOCK or tag == 'details':
            self.handle_data('\n\n')

    def handle_data(self, data):
        if not any(hidden for _, hidden in self.stack):
            self.text.append(data)


def check_disclosures(readme):
    opening = re.split(r'^ {0,3}(?:##[ \t]+|<h2\b)', readme, maxsplit=1, flags=re.IGNORECASE | re.MULTILINE)[0]
    opening = re.sub(r'^ {0,3}#{1,6}(?:[ \t]+|$)[^\n]*$|^(?: {4}|\t)[^\n]*$', '', opening, flags=re.MULTILINE)
    opening = re.sub(r'^[^\n]+\n {0,3}(?:=+|-+)[ \t]*$', '', opening, flags=re.MULTILINE)
    opening = re.sub(r'^\s*\[[^]\n]+\]:[^\n]*$', '', opening, flags=re.MULTILINE)
    for pattern in (INLINE_LINK, REFERENCE_LINK):
        opening = pattern.sub(lambda link: '' if link[1] else link[2], opening)
    paragraphs = re.split(r'\n[ \t]*\n', ''.join(PageHTML(opening).text))
    prose = [' '.join(part.translate(str.maketrans('', '', '*_')).split()) for part in paragraphs]
    for disclosure in DISCLOSURES:
        require(any(disclosure in part for part in prose), f'Missing README disclosure: {disclosure}')
    require(any(all(item in part for item in DISCLOSURES) for part in prose),
            'Missing README disclosure paragraph: all three sentences must appear together')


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
        destinations = LINK.findall(contents) + REFERENCE.findall(contents) + PageHTML(contents).links
        for destination in destinations:
            url = urlsplit(destination.strip().removeprefix('<').removesuffix('>'))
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
    scripts -= {Path(__file__).resolve(), ROOT / '.github/test_check_research_notes.py'}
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
    rendered = {path: rendered_markdown(contents) for path, contents in markdown.items()}
    check_disclosures(rendered[ROOT / 'README.md'])
    count = check_links(rendered)
    check_calculations(paths, markdown[ROOT / 'cycle-01.md'])
    print(f'Checked 3 README disclosures, {count} relative Markdown links and the exact Cycle 1 script.')


if __name__ == '__main__':
    main()
