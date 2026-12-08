"""Offline public artifact checks. Uses only Python's standard library."""

import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import shutil
import stat
import tempfile
from zipfile import ZipFile, ZipInfo

FILE_MODE = stat.S_IFREG | 0o644
LINK_MODE = stat.S_IFLNK | 0o777
ZIP_EPOCH = (1980, 1, 1, 0, 0, 0)
ALIASES = {
    'CLAUDE.md': 'AGENTS.md',
    'GEMINI.md': 'AGENTS.md',
    '.github/copilot-instructions.md': '../AGENTS.md',
    **{f'{directory}/skills': '../.claude/skills' for directory in (
        '.agents', '.cursor', '.gemini', '.opencode', '.github')},
}
DEMO = 'examples/before-after.svg'
PLUGIN = '.claude-plugin/plugin.json'
MARKETPLACE = '.claude-plugin/marketplace.json'
GEMINI_EXTENSION = 'gemini-extension.json'
PLUGIN_NAME = 'sensai-seo-skills'
MAX_FILE_BYTES = 256 * 1024
FILES = {'AGENTS.md', 'CHANGELOG.md', 'LICENSE', 'README.md',
         'examples/bluf.md', 'examples/eav.md', 'examples/query-expansion.md',
         'examples/chunk-optimizer.md', 'examples/claim-source-checker.md', 'examples/eeat-evaluator.md',
         'examples/information-density-checker.md', 'examples/lexical-expander.md', DEMO,
         'evals/README.md', 'evals/fixtures/cases.json', 'evals/results.json',
         'evals/fixtures/comparison.json', 'evals/comparison-results.json', 'evals/COMPARISON.md',
         'evals/check_artifacts.py', '.github/workflows/artifact-checks.yml',
         PLUGIN, MARKETPLACE, GEMINI_EXTENSION}
KINDS = {'typical', 'adjacent', 'out-of-scope', 'held-out-mixed', 'explicit', 'embedded'}
MEASURES = {'artifact_correctness', 'discovery', 'explicit_invocation', 'automatic_activation', 'answer_quality'}
EXPERIMENT = 'claim-source-checker'
REVISION_CASES = {'eav-extractor-adjacent', 'eeat-evaluator-adjacent'}
FRONTMATTER = re.compile(r'\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: ([A-Za-z][^:#\n]* [^:#\n]+)\n---\n\n\S')
BADGE_URL = 'https://github.com/sensai-academy/sensai-free-skills/actions/workflows/artifact-checks.yml'
BADGE = f'[![Artifact checks]({BADGE_URL}/badge.svg?branch=main&event=push)]({BADGE_URL})'
PUBLIC_URLS = {'https://github.com/sensai-academy/sensai-free-skills.git',
               'https://github.com/sensai-academy/sensai-free-skills/releases/tag/v1.2.0',
               'https://sensai.io/en/free-skills/?utm_source=github&utm_medium=readme&utm_campaign=free_skills',
               'https://sensai.io/en'}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def behavior_hash(root):
    paths = sorted([root / 'AGENTS.md', *(root / '.claude/skills').glob('*/SKILL.md')])
    digest = hashlib.sha256()
    for path in paths:
        digest.update(path.relative_to(root).as_posix().encode() + b'\0' + path.read_bytes() + b'\0')
    return digest.hexdigest()


def read_json(path):
    def unique(items):
        data = dict(items)
        require(len(items) == len(data), 'Duplicate JSON key')
        return data

    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique)


def validate_evals(root, slugs):
    cases = read_json(root / 'evals/fixtures/cases.json')
    evaluated_slugs = slugs | {EXPERIMENT}
    require(isinstance(cases, list), 'Invalid fixture collection')
    indexed = {}
    for case in cases:
        require(isinstance(case, dict) and set(case) == {
            'case_id', 'slug', 'type', 'prompt', 'expected_slug', 'expectation'}, 'Invalid fixture fields')
        slug, kind, key = case['slug'], case['type'], case['case_id']
        require(slug in evaluated_slugs and kind in KINDS and key == f'{slug}-{kind}' and key not in indexed,
                'Invalid or duplicate fixture ID')
        required_slug = case['expected_slug']
        require((kind == 'out-of-scope' and required_slug is None)
                or (kind == 'adjacent' and required_slug in evaluated_slugs - {slug})
                or (kind not in {'out-of-scope', 'adjacent'} and required_slug == slug), 'Invalid expected route')
        require(all(isinstance(case[field], str) and case[field].strip() for field in ('prompt', 'expectation')),
                'Empty fixture prompt or expectation')
        indexed[key] = case
    require(set(indexed) == {f'{slug}-{kind}' for slug in evaluated_slugs for kind in KINDS}, 'Missing fixture')

    report = read_json(root / 'evals/results.json')
    digest_fields = {'behavior_sha256', 'original_behavior_sha256', 'revised_behavior_sha256'}
    require(isinstance(report, dict) and set(report) == digest_fields | {'results'}
            and all(re.fullmatch(r'[a-f0-9]{64}', report[key]) for key in digest_fields)
            and behavior_hash(root) == report['behavior_sha256'] and isinstance(report['results'], list)
            and ((EXPERIMENT in slugs) == (report['behavior_sha256'] == report['revised_behavior_sha256']))
            and report['original_behavior_sha256'] != report['revised_behavior_sha256'],
            'Evidence digest or collection is invalid')
    seen = set()
    revised_quality = {'Claude Code': 0, 'Codex CLI': 0}
    revised_distinction = 0
    for row in report['results']:
        require(isinstance(row, dict) and set(row) == {
            'case_id', 'slug', 'type', 'client', 'client_version', 'model', 'date', 'attempt', 'round',
            'expectation', 'note', *MEASURES}, 'Invalid evidence fields')
        key = row['case_id']
        require(key in indexed and all(row[name] == indexed[key][name] for name in ('slug', 'type', 'expectation')),
                'Evidence does not match fixture')
        require(row['client'] in {'Claude Code', 'Codex CLI', 'Cursor Agent CLI', 'Pi'}
                and type(row['attempt']) is int and row['attempt'] >= 1
                and type(row['round']) is int and row['round'] in {1, 2}
                and (row['round'] == 1 or key in REVISION_CASES or row['slug'] == EXPERIMENT)
                and all(isinstance(row[field], str) and row[field].strip()
                        for field in ('client_version', 'model', 'date', 'note')),
                'Invalid evidence metadata')
        date.fromisoformat(row['date'])
        status = {'pass', 'fail', 'not_run'}
        require(all(row[measure] in status for measure in MEASURES), 'Invalid evidence status')
        item = key, row['client'], row['attempt'], row['round']
        require(item not in seen, 'Duplicate evidence attempt')
        seen.add(item)
        client = row['client']
        if row['round'] == 2 and client in revised_quality:
            if row['slug'] == EXPERIMENT and row['answer_quality'] == 'pass':
                revised_quality[client] += 1
            if row['type'] == 'adjacent' and row['automatic_activation'] == 'pass':
                revised_distinction += 1
    required = {(key, client, attempt, round_number) for key, case in indexed.items()
                for client in ('Claude Code', 'Codex CLI')
                for attempt in range(1, 4 if case['type'] == 'typical' else 2)
                for round_number in ((1, 2) if key in REVISION_CASES or case['slug'] == EXPERIMENT else (1,))}
    required.add((f'{EXPERIMENT}-explicit', 'Claude Code', 2, 1))
    required.add((f'{EXPERIMENT}-explicit', 'Claude Code', 2, 2))
    require(required <= seen, 'Missing declared client attempts')
    require({item for item in seen if item[3] == 2} == {item for item in required if item[3] == 2},
            'Unexpected revision attempt')
    approved = revised_quality['Claude Code'] >= 8 and revised_quality['Codex CLI'] >= 7 and revised_distinction == 6
    require((EXPERIMENT in slugs) == approved, 'Experimental skill does not meet the recorded release gate')


def validate_comparison(root, slugs):
    def texts(items):
        return isinstance(items, list) and len(items) == 3 and all(isinstance(s, str) and s.strip() for s in items)

    cases = read_json(root / 'evals/fixtures/comparison.json')
    seen = set()
    for case in cases:
        require(set(case) == {'slug', 'fixture', 'holdout'} and case['slug'] in slugs - seen
                and texts(case['fixture']) and set(case['holdout']) == {'prompt', 'checks'}
                and isinstance(case['holdout']['prompt'], str) and case['holdout']['prompt'].strip()
                and texts(case['holdout']['checks']), 'Invalid comparison rubric')
        seen.add(case['slug'])
    require(seen == slugs, 'Missing comparison rubric')
    report = read_json(root / 'evals/comparison-results.json')
    require(set(report) == {'date', 'clients'} and set(report['clients']) == {'claude', 'codex'},
            'Invalid comparison report')
    date.fromisoformat(report['date'])
    for client, data in report['clients'].items():
        require(set(data) == {'client_version', 'results'} and data['client_version'].strip(),
                'Missing comparison client version')
        seen = set()
        for row in data['results']:
            require(set(row) == {'client', 'slug', 'model', 'judge', 'pairs'} and row['client'] == client
                    and row['slug'] in slugs - seen and row['model'].strip() and row['judge'].strip()
                    and row['model'] != row['judge'], 'Invalid comparison model or skill')
            seen.add(row['slug'])
            pairs = set()
            for pair in row['pairs']:
                key = pair['set'], pair['attempt']
                require(set(pair) == {'set', 'attempt', 'with', 'without', 'skill_load_observed'}
                        and type(pair['attempt']) is int and key not in pairs
                        and type(pair['skill_load_observed']) is bool
                        and all(isinstance(pair[arm], list) and len(pair[arm]) == 3
                                and all(type(bit) is bool for bit in pair[arm]) for arm in ('with', 'without')),
                        'Invalid comparison pair')
                pairs.add(key)
            require(pairs == {(kind, attempt) for kind in ('fixture', 'holdout') for attempt in (1, 2)},
                    'Comparison pair missing')
        require(seen == slugs and len({row['model'] for row in data['results']}) == 1,
                'Comparison skill missing or model changed')


def validate_manifests(root):
    versions = re.findall(r'(?m)^## v([0-9]+\.[0-9]+\.[0-9]+)$', (root / 'CHANGELOG.md').read_text(encoding='utf-8'))
    require(versions, 'No released version in changelog')
    version = versions[0]
    plugin = read_json(root / PLUGIN)
    require(set(plugin) == {'name', 'description', 'version', 'author', 'homepage', 'repository', 'license', 'keywords'}
            and plugin['name'] == PLUGIN_NAME
            and not re.search(r'claude|official|plugin', plugin['name'], re.I)
            and plugin['version'] == version and plugin['license'] == 'MIT'
            and plugin['author'] == {'name': 'SensAI Academy', 'url': 'https://sensai.io'}
            and plugin['homepage'] == 'https://sensai.io/en/free-skills/'
            and plugin['repository'] == 'https://github.com/sensai-academy/sensai-free-skills'
            and isinstance(plugin['description'], str) and plugin['description'].strip()
            and isinstance(plugin['keywords'], list) and plugin['keywords']
            and all(isinstance(k, str) and k.strip() for k in plugin['keywords']), 'Invalid plugin manifest')
    market = read_json(root / MARKETPLACE)
    entries = market.get('plugins')
    require(isinstance(market.get('name'), str) and isinstance(market.get('owner'), dict)
            and isinstance(entries, list) and len(entries) == 1 and entries[0].get('name') == PLUGIN_NAME
            and entries[0].get('source') == './' and entries[0].get('version', version) == version,
            'Invalid marketplace manifest')
    gemini = read_json(root / GEMINI_EXTENSION)
    require(set(gemini) == {'name', 'version', 'description', 'contextFileName'}
            and gemini['name'] == PLUGIN_NAME and gemini['version'] == version
            and gemini['contextFileName'] == 'GEMINI.md' and gemini['description'].strip(),
            'Invalid Gemini extension manifest')


def verify_demo(path):
    # This one image may contain static shapes and plain text only, not active SVG features.
    root = r'<svg xmlns="http:[/][/]www\.w3\.org/2000/svg" viewBox="0 0 [0-9]+ [0-9]+" role="img" aria-labelledby="demo-title">'
    title = r'<title id="demo-title">[^<>&\n]+</title>'
    rect = r'<rect x="[0-9]+" y="[0-9]+" width="[0-9]+" height="[0-9]+" rx="[0-9]+" fill="#[0-9a-f]{6}"/>'
    text = r'<text x="[0-9]+" y="[0-9]+" fill="#[0-9a-f]{6}" font-family="sans-serif" font-size="[0-9]+" font-weight="(?:400|700)">[^<>&\n]+</text>'
    require(path.stat().st_size <= 8192 and re.fullmatch(
        root + r'\n  ' + title + r'(?:\n  (?:' + rect + '|' + text + r'))+\n</svg>\n',
        path.read_text(encoding='utf-8')), 'Invalid static demo SVG')


def write_zip(path, entries):
    with ZipFile(path, 'w') as archive:
        for name, (mode, content) in sorted(entries.items()):
            info = ZipInfo(name, ZIP_EPOCH)
            info.create_system = 3
            info.external_attr = mode << 16
            archive.writestr(info, content)


def verify_tree(root, aliases):
    slugs = {path.parent.name for path in root.glob('.claude/skills/*/SKILL.md')}
    require(slugs, 'No skills found')
    # skills/ holds real copies of the canonical .claude/skills/ for plugin and directory installs.
    require({path.parent.name for path in root.glob('skills/*/SKILL.md')} == slugs, 'Root skills/ copy mismatch')
    files = FILES | {f'{folder}/{slug}/SKILL.md' for slug in slugs for folder in ('.claude/skills', 'skills')}
    relative = lambda path: path.relative_to(root).as_posix()
    actual = set()
    paths = (path for child in root.iterdir() if child.name != '.git'
             for path in (child, *(child.rglob('*') if child.is_dir() and not child.is_symlink() else ())))
    for path in paths:
        name = relative(path)
        if path.is_symlink():
            require(name in aliases and path.exists() and path.readlink().as_posix() == aliases[name],
                    'Unexpected or broken alias')
        elif path.is_dir():
            require(any(p.startswith(name + '/') for p in files | aliases.keys()), 'Unexpected directory')
            continue
        else:
            require(name in files and path.is_file() and not path.stat().st_mode & 0o111
                    and path.stat().st_size <= MAX_FILE_BYTES, 'Unexpected file, file mode or file size')
        actual.add(name)
    require(actual == files | aliases.keys(), 'Unexpected file set')
    for slug in slugs:
        require((root / 'skills' / slug / 'SKILL.md').read_bytes()
                == (root / '.claude/skills' / slug / 'SKILL.md').read_bytes(), 'Root skills/ copy mismatch')
    validate_manifests(root)
    for name in files:
        if name.endswith('/SKILL.md'):
            match = FRONTMATTER.match((root / name).read_text(encoding='utf-8'))
            require(match and match[1] == Path(name).parent.name and len(match[2]) <= 1024
                    and match[2] == match[2].strip(), 'Invalid skill frontmatter')
        if name.lower().endswith('.md'):
            text = (root / name).read_text(encoding='utf-8')
            if name == 'README.md':
                require(text.count(f'\n{BADGE}\n') == 1, 'Expected exactly one artifact-check badge')
                require(re.search(r'^!\[[^]\n]+\]\(examples/before-after\.svg\)$', text, re.M),
                        'Demo image has no text alternative')
                text = text.replace(f'\n{BADGE}\n', '\n', 1)
            inline = re.compile(r'\[[^\[\]\n]+\]\(([^()\s]+)\)')
            require('<' not in text and '](' not in inline.sub('', text)
                    and not re.search(r'(?m)^\s*\[[^\]\n]+\]:|\]\[|\\[\[\]()\n]', text), 'Unsupported link syntax')
            urls = set(re.findall(r'''(?i)\b[a-z][a-z\d+.-]*://[^\s<>()`"']+|(?<!\w)(?://|www\.)[\w.-]+[^\s<>()`"']*''', text))
            require(urls <= (PUBLIC_URLS if name == 'README.md' else set()), 'Unexpected URL')
            for target in inline.findall(text):
                candidate = (Path(name).parent / target).as_posix()
                require(target in PUBLIC_URLS or candidate in files, 'Broken or unapproved link')
    verify_demo(root / DEMO)
    validate_evals(root, slugs)
    validate_comparison(root, slugs)
    return files


def smoke_copy(root):
    with tempfile.TemporaryDirectory() as scratch:
        project = Path(scratch)
        source = root / '.claude/skills/bluf-generator'
        for folder in set(ALIASES) - {'CLAUDE.md', 'GEMINI.md', '.github/copilot-instructions.md'}:
            destination = project / folder / source.name
            shutil.copytree(source, destination)
            require(list(destination.iterdir()) == [destination / 'SKILL.md']
                    and (destination / 'SKILL.md').read_bytes() == (source / 'SKILL.md').read_bytes(),
                    'Single-folder copy mismatch')


def build(root, output):
    files = verify_tree(root, ALIASES)
    output.mkdir()
    for suffix, aliases in (('', ALIASES), ('-portable', {})):
        path = output / f'check{suffix}.zip'
        entries = {name: (FILE_MODE, (root / name).read_bytes()) for name in files}
        entries.update({name: (LINK_MODE, target.encode()) for name, target in aliases.items()})
        write_zip(path, entries)
        path.with_suffix('.zip.sha256').write_bytes(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n'.encode())
        with tempfile.TemporaryDirectory() as temp, ZipFile(path) as archive:
            unpacked = Path(temp)
            require(archive.namelist() == sorted(entries), 'Archive layout mismatch')
            for info in archive.infolist():
                name = info.filename
                mode, payload = entries[name]
                require(info.external_attr == mode << 16 and archive.read(info) == payload, 'Archive entry mismatch')
                destination = unpacked / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                if name in aliases:
                    destination.symlink_to(aliases[name])
                else:
                    destination.write_bytes(payload)
            verify_tree(unpacked, aliases)
            smoke_copy(unpacked)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--build', type=Path, help='Build and check both archive layouts on POSIX')
    mode.add_argument('--staging', action='store_true', help='Check a staged POSIX tree')
    args = parser.parse_args()
    try:
        if args.build:
            build(args.root, args.build)
        elif args.staging:
            verify_tree(args.root, ALIASES)
        else:
            verify_tree(args.root, {})
            smoke_copy(args.root)
    except (ValueError, KeyError, TypeError, OSError):
        parser.exit(1, 'Artifact checks failed: invalid layout, content, fixture or evidence.\n')
    print('Artifact checks passed (no models used).')
