# 범용 분석 게이트 (261011): python output/261011/gate_unit.py <corpus_id> <assignments.json>
# 검사: M = meta.items, ID 중복 0, 배점 합 100, 인용 시작 줄에 문항 번호 표지 존재, 페이지 파일 존재, 필수 필드.
import json, re, sys
from decimal import Decimal
from pathlib import Path
u, ap = sys.argv[1], sys.argv[2]
L = (Path('corpus') / u / 'transcript.md').read_text(encoding='utf8').splitlines()
meta = (Path('corpus') / u / 'meta.yml').read_text(encoding='utf8')
N = int(re.search(r'^items:\s*(\d+)', meta, re.M)[1])
rows = json.loads(Path(ap).read_text(encoding='utf8'))
w = []
for r in rows:
    lo, hi = r['lines']
    num = re.sub(r'\D', '', r['id'])
    # 변환에서 자동 번호가 유실된 유닛: 번호 대신 발문 표지(점]/점)/?)가 시작 줄 또는 다음 줄에 있는지 본다
    lost = r.get('num_lost')
    stem_ok = lost and any(re.search(r'(점 ?\]|점\)|\?)', L[j]) for j in range(lo - 1, min(lo + 1, len(L))))
    if not (1 <= lo <= hi <= len(L)) or (num not in L[lo - 1] and not stem_ok):
        w.append('%s: start line %d lacks item number' % (r['id'], lo))
    if not (Path('corpus/_images') / u / r['page']).exists():
        w.append(r['id'] + ': page missing')
    for k in ('type', 'given', 'action', 'solution', 'trap'):
        if not r.get(k):
            w.append(r['id'] + ': missing ' + k)
ids = [r['id'] for r in rows]
rep = dict(unit=u, N_meta=N, M=len(rows), duplicates=sorted({i for i in ids if ids.count(i) > 1}),
           score_total=str(sum(Decimal(str(r['score'])) for r in rows)), warnings=w,
           type_counts={t: sum(1 for r in rows if r['type'] == t) for t in sorted({r['type'] for r in rows})},
           independence='author-selfcheck (Claude Opus 5.5)')
rep['pass'] = N == len(rows) and not rep['duplicates'] and not w and Decimal(rep['score_total']) == 100
out = Path(ap).with_name(Path(ap).name.replace('_assignments.json', '_gate.json'))
out.write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding='utf8')
print(json.dumps(rep, ensure_ascii=False))
sys.exit(0 if rep['pass'] else 1)
