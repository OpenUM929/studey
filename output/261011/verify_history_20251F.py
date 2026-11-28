# 한국사 20251F classify 원장 append 전 N=M·배점·인용·유형ID 검증 (261011, Opus author-selfcheck)
import re, json, sys
from pathlib import Path
from collections import Counter
from decimal import Decimal
u = 'EX-history-20251F'
lines = (Path('corpus') / u / 'transcript.md').read_text(encoding='utf8').splitlines()
body_end = next(i for i, l in enumerate(lines) if l.startswith('## 261008'))  # 정제 기록 앞까지
expected, labels = [], {}
mc = 0
for i, l in enumerate(lines[:body_end], 1):
    m = re.match(r'\[ 단답형(\d+) \]', l)
    if m:
        expected.append('단답' + m[1]); labels[expected[-1]] = i; continue
    if re.match(r'(\d+\. )?다음|\d+\. (밑줄|준구)', l) and i >= 46:
        mc += 1; expected.append('선택%d' % mc); labels[expected[-1]] = i
rows = json.loads(Path('output/261008/261008_history_20251F_assignments.json').read_text(encoding='utf8'))
obs = [r['id'] for r in rows]
warn = []
cat = Path('analysis/catalog/history.md').read_text(encoding='utf8')
for r in rows:
    lo, hi = r['lines']
    if labels.get(r['id']) != lo: warn.append('%s: start line %s != stem %s' % (r['id'], lo, labels.get(r['id'])))
    seg = '\n'.join(lines[lo - 1:hi + 1])
    sc = re.search(r'\[\s*(\d+(?:\.\d+)?)\s*점', seg)
    if not sc or Decimal(sc[1]) != Decimal(str(r['score'])): warn.append('%s: score %s vs %s' % (r['id'], sc and sc[1], r['score']))
    if not Path(r['page_path']).exists(): warn.append(r['id'] + ': page missing')
    fam = r['type'].split('×')[0].replace('한국사:', '')
    if fam not in cat: warn.append(r['id'] + ': type %s not in catalog' % fam)
    for k in ['given', 'action', 'solution', 'trap', 'thought', 'type']:
        if not r.get(k): warn.append(r['id'] + ': missing ' + k)
rep = dict(unit=u, expected_n=len(expected), observed_m=len(obs),
           missing=sorted(set(expected) - set(obs)), extra=sorted(set(obs) - set(expected)),
           duplicates=[k for k, n in Counter(obs).items() if n > 1], order_equal=expected == obs,
           score_total=str(sum(Decimal(str(r['score'])) for r in rows)), warnings=warn,
           type_counts=dict(Counter(r['type'].split('×')[0] for r in rows)),
           independence='author-selfcheck (Claude Opus 5.5, 261011)')
rep['pass'] = not (rep['missing'] or rep['extra'] or rep['duplicates'] or warn) and rep['order_equal'] and len(obs) == 30 and Decimal(rep['score_total']) == 100
Path('output/261011/261011_history_20251F_gate.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding='utf8')
print(json.dumps(rep, ensure_ascii=False, indent=2)); sys.exit(0 if rep['pass'] else 1)
