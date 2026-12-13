"""Smoke test the fictional pair and its rendered appendix. Requires PyYAML."""
from html.parser import HTMLParser
from pathlib import Path
import re
from fractions import Fraction
import yaml

root = Path(__file__).resolve().parents[1]
raw = [(root / 'examples' / (name+'.yaml')).read_text() for name in ('intent','decisions')]
intent, log = map(yaml.safe_load, raw)
assert intent['revision'] == log['intent_revision'] and intent['change'] == log['change']
rules = intent['requirements'] + intent['invariants']
records = rules + intent['acceptance'] + log['decisions']
ids = {record['id'] for record in records}
assert len(ids) == len(records)
for entry in intent['acceptance']:
    assert set(entry['covers']) <= {rule['id'] for rule in rules}
for entry in log['decisions']:
    assert set(entry['affects']) <= ids
    if entry['status'] == 'superseded':
        assert entry['superseded_by'] in {d['id'] for d in log['decisions']}
for rule in rules:
    assert rule['source'] in ids.union(intent['sources'])

class Appendix(HTMLParser):
    active = False
    def handle_starttag(self, tag, attrs):
        if tag == 'pre':
            self.active = True
            blocks.append('')
    def handle_data(self, data):
        if self.active:
            blocks[-1] += data
    def handle_endtag(self, tag):
        if tag == 'pre':
            self.active = False

blocks = []
Appendix().feed((root / 'slides/index.html').read_text())
assert '\n'.join(blocks)+'\n' == ''.join(raw)
print('Example IDs, references, revisions and appendix agree.')

# The article illustrates why checking the threshold alone is insufficient.

assert intent['change'] == 'SURVEY-42'
assert set(intent['sources']) == {'SURVEY-42', 'DEC-01'}
assert any(r['id'] == 'INV-02' and r['source'] == 'DEC-01' for r in rules)
story = root / 'blog' / 'what-the-diff-doesnt-tell-you'
markdown = (story / 'article.md').read_text()
assert re.findall(r'```yaml\n(.*?)```', markdown, re.S) == raw
blocks.clear()
Appendix().feed((story / 'index.html').read_text())
assert blocks == [s.rstrip() for s in raw]
for figure, groups, result in [
    ('sixth-response', [(6, '7.5'), (5, '8')], 5),
    ('three-reports', [(11, '8'), (5, '8'), (5, '9')], 3),
]:
    assert all(count >= 5 for count, _ in groups)
    assert groups[0][0] - sum(n for n, _ in groups[1:]) == 1
    totals = [count * Fraction(mean) for count, mean in groups]
    assert totals[0] - sum(totals[1:]) == result
    equation = ' − '.join(map(str, totals)) + ' = ' + str(result)
    image = (story / 'diagrams' / (figure + '.svg')).read_text().strip()
    assert equation in image
    for edition in (story / 'index.html', root / 'slides' / 'index.html'):
        assert image in edition.read_text(), f'Rebuild {edition}'
print('Survey arithmetic, shared diagrams and article YAML agree.')
