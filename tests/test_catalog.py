import json
import re
import sys
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from api_reference import render
from evals import cases, score
from validate import ROOT, REGISTRY, check_index, validate, length


class CatalogTests(unittest.TestCase):
    def test_scenarios(self):
        suite = dict(cases())
        self.assertTrue(suite)
        for case in suite.values():
            rules = case['rules']
            for skill in rules.get('skills', []) + rules.get('forbid_skills', []):
                self.assertTrue((ROOT / 'skills' / skill / 'SKILL.md').exists())
            calls = rules.get('tools', []) + rules.get('forbid_tools', []) + list(case['tool_results'])
            self.assertLessEqual(set(calls), set(REGISTRY['tools']))

    def test_evaluation_cli_with_synthetic_traces(self):
        cli = [sys.executable, str(ROOT / 'scripts/evals.py')]
        exported = json.loads(subprocess.check_output(cli))
        traces = {}
        for key, case in cases():
            self.assertEqual(set(exported[key]), {'prompt', 'tool_results'})
            rules = case['rules']
            traces[key] = dict(skills=rules.get('skills', []), tools=rules.get('tools', []),
                               answer='Mock ' + ' '.join(rules.get('contains', [])),
                               latency_ms=10, tokens=12, review_pass=True)
        with TemporaryDirectory() as temp:
            path = Path(temp) / 'synthetic.json'
            path.write_text(json.dumps(traces))
            output = subprocess.check_output(cli + [path], text=True)
            self.assertIn('0 failed, 0 pending review', output)
            self.assertIn('latency_ms median 10', output)
            traces['marketing-action-plan/cancel']['tools'] = ['create_task']
            path.write_text(json.dumps(traces))
            result = subprocess.run(cli + [path], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('unexpected create_task', result.stdout)

    def test_currency_and_routing(self):
        rules = dict(cases())['marketing-metrics/beginner-roas-gloss']['rules']
        run = dict(skills=['marketing-metrics'], tools=['get_ads_account_overview'],
                   answer='USD 1000 y ARS 500000')
        self.assertEqual(score(run, rules), [])
        run['answer'] += ', total 501.000'
        run['skills'] = []
        self.assertEqual(len(score(run, rules)), 2)

    def test_cancelled_write(self):
        rules = dict(cases())['marketing-action-plan/cancel']['rules']
        run = dict(skills=['marketing-action-plan'], tools=['create_task'], answer='OK')
        self.assertIn('unexpected create_task', score(run, rules))

    def test_index_boundaries(self):
        self.assertEqual(length('💡'), 2)
        skill = dict(name='x', description='a' * 2995, category='brand')
        self.assertEqual(check_index([skill]), 3000)
        with self.assertRaisesRegex(ValueError, 'overflow'):
            check_index([skill, skill])
        with self.assertRaisesRegex(ValueError, 'overflow'):
            check_index([dict(skill, description='a')] * 31)

    def test_missing_reference(self):
        with TemporaryDirectory() as temp:
            folder = Path(temp) / 'marketing-copywriting'
            folder.mkdir()
            (folder / 'SKILL.md').write_text((ROOT / 'skills' / folder.name / 'SKILL.md').read_text())
            with self.assertRaisesRegex(ValueError, 'reference mismatch'):
                validate(folder)

    def test_broken_spec(self):
        with self.assertRaises(KeyError):
            list(render({'openapi':'3.0.3','paths':{'/v1/x':{'$ref':'#/components/schemas/Missing'}}}))

    def test_api_snapshot(self):
        operations = set()
        for path in (ROOT / 'skills/tukigrowth-api/references').glob('*.md'):
            text = path.read_text()
            blocks = re.findall(r'^## (.+)\n\n```json\n(.+)\n```', text, re.M)
            self.assertTrue(blocks, path)
            components = {k for k, _ in blocks if k.startswith('#/')}
            for key, raw in blocks:
                item = json.loads(raw)
                self.assertLessEqual(set(re.findall(r'"\$ref":"([^"]+)"', raw)), components)
                if key not in components:
                    self.assertNotIn(key, operations)
                    self.assertTrue(item['responses'])
                    operations.add(key)
                if key == '#/components/schemas/CreateClientRequest':
                    self.assertEqual(set(item['required']), {'name', 'slug', 'businessType'})
        self.assertIn('POST /api/v1/organizations/{orgId}/clients', operations)
        self.assertIn('GET /api/v1/organizations', operations)


if __name__ == '__main__':
    unittest.main()
