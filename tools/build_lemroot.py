"""Build lemroot.json: {lemma: root} for every lemma in forms.json, from the Quranic Arabic Corpus tags in grammar/1..114.json.
The Exercise tab uses it to offer plural and verb-form options from the same root.
Usage (from the repo root): python3 tools/build_lemroot.py"""
import json, re, collections, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
forms = json.load(open(os.path.join(ROOT, 'forms.json'), encoding='utf-8'))
want = set(forms['n']) | set(forms['v'])
cnt = collections.defaultdict(collections.Counter)
for s in range(1, 115):
    for ay in json.load(open(os.path.join(ROOT, 'grammar', f'{s}.json'), encoding='utf-8')):
        for w in ay:
            for seg in w[2]:
                tag = seg[2] or ''
                m, r = re.search(r'LEM:([^|]+)', tag), re.search(r'ROOT:([^|]+)', tag)
                if m and r and m.group(1) in want: cnt[m.group(1)][r.group(1)] += 1
out = {l: c.most_common(1)[0][0] for l, c in sorted(cnt.items())}
json.dump(out, open(os.path.join(ROOT, 'lemroot.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'of', len(want), 'lemmas have a root')
