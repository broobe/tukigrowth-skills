"""Validate published bundles and build the documentation catalog."""
import argparse
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = json.loads((ROOT / 'scripts/registry.json').read_text())
CATEGORIES = 'metrics objectives strategy content paid_media email seo_web ecommerce brand promotions'.split()
SECTIONS = 'general business-context brand-manual strategy content ecommerce services ads email crm market-insights pr-speaking analytics projects tasks offer-units members modules integrations'.split()
CONTEXT = (ROOT / 'scripts/context.md').read_text()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def length(text):
    return len(text.encode('utf-16-le')) // 2


def check_index(skills):
    # Every filtered index is a subset. The full set bounds all module combinations.
    ordered = sorted(skills, key=lambda m: (CATEGORIES.index(m['category']), m['name']))
    used = 0
    for i, m in enumerate(ordered):
        line = f"- {m['name']}: {' '.join(m['description'].split())}"
        used += length(line)
        require(i < 30 and used <= 3000, f"Index overflow from {m['name']} ({used} chars)")
    return used


def evaluate_files(folder):
    data = json.loads((folder / 'evals/evals.json').read_text())
    rows = data['evals']
    require(data['skill_name'] == folder.name and 0 < len(rows) <= 50, folder)
    for key in ('id', 'name'):
        require(len({str(r[key]) for r in rows}) == len(rows), f'{folder}: duplicate {key}')
    for row in rows:
        require(all(isinstance(row[k], str) and row[k].strip()
                    for k in ('name', 'prompt', 'expected_output')), row)
    return rows


def validate(folder, sync=False):
    p = folder / 'SKILL.md'
    front, body = p.read_text().split('---\n', 2)[1:]
    meta = yaml.safe_load(front)
    key = folder.name
    require(meta['name'] == key and re.fullmatch('[a-z0-9-]+', key), key)
    require(re.fullmatch(r'(0|[1-9]\d*)(\.(0|[1-9]\d*)){2}', meta['version']), key)
    require(0 < len(meta['description'].strip()) <= 260 and body.strip(), key)
    refs = set(re.findall(r'references/[\w./-]+\.(?:md|json|txt|yaml|yml)', body))
    actual = {str(p.relative_to(folder)) for p in (folder / 'references').rglob('*') if p.is_file()}
    require(refs == actual, f'{key}: reference mismatch {refs ^ actual}')
    if key == 'tukigrowth-api':
        return meta
    if sync:
        old = re.search(r'(?m)^# .+\n\n([^\n]+(?:\n[^\n]+)*)', body)
        require(old and old[1].startswith('For a general concept'), key)
        body = body[:old.start(1)] + CONTEXT.rstrip() + body[old.end(1):]
        p.write_text('---\n' + front + '---\n' + body)
    require(CONTEXT in body and length(body) <= 40000, f'{key}: context or size')
    require(meta['category'] in CATEGORIES, key)
    require(0 < len(meta['tags']) <= 12 and all(re.fullmatch('[a-z0-9_-]{1,40}', t) for t in meta['tags']), key)
    rules = meta.get('eligibility', {})
    require(set(rules.get('modules', [])) <= set(REGISTRY['modules']), key)
    require(set(rules.get('sections', [])) <= set(SECTIONS), key)
    loading = meta['loading']
    mode = loading['mode']
    require(mode in ('section', 'after_tool', 'on_demand', 'always'), key)
    if mode == 'section':
        require(rules.get('sections') and 0 < length(loading['sectionSummary'].strip()) <= 600, key)
    if mode == 'after_tool':
        require(loading.get('afterTools'), key)
    text = body
    for ref in refs:
        content = (folder / ref).read_text()
        require(length(content) <= 40000, ref)
        text += '\n' + content
    calls = set(re.findall(r'`((?:get|list|create|update|apply|propose|read|publish|cancel|load|validate|generate|repurpose|optimize|delegate|analyze|set)_[a-z_]+)`', text))
    unknown = calls.union(loading.get('afterTools', [])) - set(REGISTRY['tools'])
    require(not unknown, f'{key}: unknown tools {unknown}')
    files = [f for f in folder.rglob('*') if f.is_file()]
    sizes = [f.stat().st_size for f in files]
    require(len(files) <= 50 and max(sizes) <= 200000 and sum(sizes) <= 1000000, key)
    require(all(f.suffix in {'.md', '.json', '.txt', '.yaml', '.yml'} for f in files), key)
    return meta


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sync', action='store_true', help='refresh shared context and README table')
    parser.add_argument('--app', type=Path, help='compare registry with TukiGrowth application directory')
    args = parser.parse_args()
    if args.app:
        tools = (args.app / 'lib/ai/assistant/tools.ts').read_text()
        modules = (args.app / 'convex/lib/clientModules.ts').read_text().split('export const CLIENT_MODULE_NAMES = [')[1].split(']')[0]
        require(set(REGISTRY['tools']) == set(re.findall('key: "([a-z_]+)"', tools)) | {'read_skill_file', 'load_skill'}, 'tool registry drift')
        require(REGISTRY['modules'] == re.findall('"([a-z_]+)"', modules), 'module registry drift')
    rows, skills, count = [], [], 0
    for folder in sorted((ROOT / 'skills').iterdir()):
        if not folder.is_dir():
            continue
        m = validate(folder, args.sync)
        n = len(evaluate_files(folder))
        count += n
        mode = m.get('loading', {}).get('mode', 'Claude Code')
        if 'loading' in m:
            skills.append(m)
        rows.append(f"| [{folder.name}](skills/{folder.name}/SKILL.md) | {m['version']} | {mode} | {n} | {m['description']} |")
    size = check_index(skills)
    readme = ROOT / 'README.md'
    start, end = '<!-- catalog -->', '<!-- /catalog -->'
    current = readme.read_text()
    expected = current.split(start)[0] + start + '\n\n| Skill | Version | Loading | Evals | Scope |\n|---|---|---|---:|---|\n' + '\n'.join(rows) + '\n\n' + end + current.split(end)[1]
    if args.sync:
        readme.write_text(expected)
    require(readme.read_text() == expected, 'Run python3 scripts/validate.py --sync')
    print(f'{len(rows)} bundles, {count} eval definitions, platform index {size}/3000 UTF-16 units')


if __name__ == '__main__':
    main()
