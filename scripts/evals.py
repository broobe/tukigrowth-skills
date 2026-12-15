"""Export evaluation inputs or score captured assistant runs without making API calls."""
import argparse
import json
import statistics
from pathlib import Path

from validate import ROOT, evaluate_files, require


def cases():
    fixtures = json.loads((ROOT / 'tests/scenarios.json').read_text())
    for folder in sorted((ROOT / 'skills').iterdir()):
        if not folder.is_dir():
            continue
        for row in evaluate_files(folder):
            key = folder.name + '/' + row['name']
            rules = fixtures.pop(key, {})
            yield key, dict(prompt=row['prompt'], tool_results=rules.pop('tool_results', {}),
                            expected_output=row['expected_output'], rules=rules)
    require(not fixtures, f'Unknown scenarios {fixtures.keys()}')


def score(run, rules):
    loaded = set(run['skills'])
    tools = run['tools']
    answer = run['answer'].lower()
    errors = []
    for field, actual in [('skills', loaded), ('tools', set(tools))]:
        for item in rules.get(field, []):
            if item not in actual:
                errors.append(f'missing {item}')
        for item in rules.get('forbid_' + field, []):
            if item in actual:
                errors.append(f'unexpected {item}')
    if rules.get('no_data_calls') and tools:
        errors.append('unexpected data call')
    for fragment in rules.get('contains', []):
        if fragment.lower() not in answer:
            errors.append(f'missing {fragment}')
    for fragment in rules.get('excludes', []):
        if fragment.lower() in answer:
            errors.append(f'unexpected {fragment}')
    if not answer.strip() or len(answer.strip().splitlines()) > rules.get('max_lines', float('inf')):
        errors.append('response length')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', nargs='?', type=Path)
    args = parser.parse_args()
    suite = dict(cases())
    if not args.runs:
        print(json.dumps({k: {f: v[f] for f in ('prompt', 'tool_results')} for k, v in suite.items()},
                         ensure_ascii=False, indent=2))
        return
    runs = json.loads(args.runs.read_text())
    require(runs and runs.keys() <= suite.keys(), 'Empty or unknown run IDs')
    failed = pending = routes = correct = 0
    for key, run in runs.items():
        case = suite[key]
        errors = score(run, case['rules'])
        if 'skills' in case['rules']:
            routes += 1
            loaded = set(run['skills'])
            required = set(case['rules']['skills'])
            excluded = set(case['rules'].get('forbid_skills', []))
            correct += required <= loaded and loaded.isdisjoint(excluded)
        if run.get('review_pass') is False:
            errors.append('rubric failed')
        elif run.get('review_pass') is not True:
            pending += 1
            print('Review', key, case['expected_output'])
        if errors:
            failed += 1
            print(key, errors)
    print(f'{len(runs)}/{len(suite)} captured, {failed} failed, {pending} pending review, routing {correct}/{routes}')
    for field in ('latency_ms', 'tokens', 'tools'):
        values = [len(r[field]) if field == 'tools' else r[field] for r in runs.values() if field in r]
        if values:
            print(field, 'median', statistics.median(values), 'n', len(values))
    if failed or pending or len(runs) != len(suite):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
