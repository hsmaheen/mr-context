"""Smoke test the fictional pair and its rendered appendix. Requires PyYAML."""
from html.parser import HTMLParser
from pathlib import Path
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
