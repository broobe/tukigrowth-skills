"""Generate offline REST references from a full, unfiltered OpenAPI export."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills/tukigrowth-api'
MARK = '<!-- Generated from OpenAPI by scripts/api_reference.py -->'


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def group(path):
    if '/clients' not in path:
        return 'organizations'
    resource = path.partition('/clients/{clientId}/')[2].split('/')[0]
    if resource in {'', 'members', 'modules', 'comments', 'activity'}:
        return 'clients'
    if resource in {'brand-profile', 'brand-manual', 'business-profile', 'offer-units', 'portfolio-items'}:
        return 'business-context'
    if resource == 'journey-framework':
        return 'strategy'
    if not re.fullmatch('[a-z0-9-]+', resource):
        raise ValueError(path)
    return resource


def render(spec):
    if not spec['openapi'].startswith('3.') or not spec['paths']:
        raise ValueError('Expected OpenAPI 3 with paths')
    refs = {}
    for ref in re.findall(r'"\$ref":"([^"]+)"', compact(spec)):
        if not ref.startswith('#/components/'):
            raise ValueError(f'Unsupported reference {ref}')
        node = spec
        for part in ref[2:].split('/'):
            node = node[part.replace('~1', '/').replace('~0', '~')]
        refs[ref] = node
    groups = defaultdict(list)
    for path, item in sorted(spec['paths'].items()):
        if not path.startswith('/v1/'):
            continue
        for method, op in sorted(item.items()):
            if method not in ('get', 'post', 'put', 'patch', 'delete', 'head', 'options', 'trace'):
                continue
            if not op.get('responses'):
                raise ValueError(f'Missing responses for {path}')
            data = dict(op)
            if item.get('parameters'):
                data['pathParameters'] = item['parameters']
            groups[group(path)].append(f'## {method.upper()} /api{path}\n\n```json\n{compact(data)}\n```')
    if not {'organizations', 'clients', 'strategy', 'ads', 'content', 'ecommerce'} <= groups.keys():
        raise ValueError('Missing core modules. Export the unfiltered spec.')
    for key, lines in groups.items():
        body = '\n\n'.join(lines)
        used = set()
        pending = [ref for ref in refs if f'"{ref}"' in body]
        while pending:
            ref = pending.pop()
            if ref in used:
                continue
            used.add(ref)
            pending.extend(re.findall(r'"\$ref":"([^"]+)"', compact(refs[ref])))
        for ref in sorted(used):
            lines.append(f'## {ref}\n\n```json\n{compact(refs[ref])}\n```')
        yield f'{key}.md', f'{MARK}\n# {key}\n\n' + '\n\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    directory = ROOT / 'references'
    expected = dict(render(json.loads(args.spec.read_text())))
    current = {p.name: p.read_text() for p in directory.glob('*.md') if p.read_text().startswith(MARK)}
    if args.check:
        if expected != current:
            raise SystemExit('OpenAPI references out of date')
    else:
        directory.mkdir(exist_ok=True)
        for name, body in expected.items():
            (directory / name).write_text(body)
        for stale in current.keys() - expected.keys():
            (directory / stale).unlink()
    print(f'{len(expected)} modules, {sum(v.count(" /api/v1/") for v in expected.values())} operations')


if __name__ == '__main__':
    main()
