# EX-math2-20252F 분석 게이트: transcript에서 기대 ID·배점 재도출 → assignments 대조, 인용 줄·페이지 존재, 정답 키 대조 (261011)
import json, re, sys
from decimal import Decimal
from pathlib import Path
u = 'EX-math2-20252F'
L = (Path('corpus') / u / 'transcript.md').read_text(encoding='utf8').splitlines()
exp = {}
for i, l in enumerate(L, 1):
    m = re.match(r'## (\d+)\.$', l)
    if m:
        exp[m[1]] = i
rows = json.loads(Path('output/261011/261011_math2_20252F_assignments.json').read_text(encoding='utf8'))
# 공식 정답 (origin_data/2025_2학기_1학년_기말/2학기 기말고사 정답 - 1학년.pdf p2, 이미지 판독)
KEY = ['4', '13', '11', '7', 'ㄴ, ㄷ', '4', '25', '4', '6', '-6', '6', '-4', '6', '13', '94', '-48', '0<m<1/6', '120', '9', '168', '2−√2', '128/9', '14']
w = []
for r in rows:
    lo, hi = r['lines']
    if exp.get(r['id']) != lo: w.append(r['id'] + ': start line')
    sc = re.search(r'\[(\d+(?:\.\d+)?)점\]', '\n'.join(L[lo - 1:hi]))
    if not sc or Decimal(sc[1]) != Decimal(str(r['score'])): w.append(r['id'] + ': score')
    if not (Path('corpus/_images') / u / r['page']).exists(): w.append(r['id'] + ': page')
    if r['answer'] != KEY[int(r['id']) - 1]: w.append(r['id'] + ': answer %s != key %s' % (r['answer'], KEY[int(r['id']) - 1]))
    for k in ['given', 'action', 'solution', 'insight', 'trap', 'type']:
        if not r.get(k): w.append(r['id'] + ': missing ' + k)
obs = [r['id'] for r in rows]
rep = dict(unit=u, expected=list(exp), observed=obs, missing=sorted(set(exp) - set(obs)), extra=sorted(set(obs) - set(exp)),
           duplicates=sorted({x for x in obs if obs.count(x) > 1}), score_total=str(sum(Decimal(str(r['score'])) for r in rows)),
           warnings=w, independence='author-selfcheck (Claude Opus 5.5) — 정답은 작성자 계산(solve_math2_20252F.py) 후 키 대조, 맹목 아님')
rep['pass'] = not (rep['missing'] or rep['extra'] or rep['duplicates'] or w) and len(obs) == 23 and Decimal(rep['score_total']) == 100
Path('output/261011/261011_math2_20252F_gate.json').write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf8')
print(json.dumps({k: v for k, v in rep.items() if k not in ('expected', 'observed')}, ensure_ascii=False))
sys.exit(0 if rep['pass'] else 1)
