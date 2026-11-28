"""Read-only, source-derived ID/score/citation gate for the 20241F proposal."""
from pathlib import Path
from collections import Counter
from decimal import Decimal
import hashlib, json, re

base=Path('output/261008')
text=Path('corpus/EX-science-20241F/transcript.md').read_text(encoding='utf-8')
lines=text.splitlines()
body=text.split('```')[1]
expected=['선택'+x for x in re.findall(r'^\s*(\d+)\.',body,re.M)]+['단답'+x for x in re.findall(r'\[\s*단답형\s*(\d+)\s*\]',body)]
rows=json.loads((base/'261008_science_20241F_assignments.json').read_text(encoding='utf-8'))
observed=[r['id'] for r in rows]
warnings=[]
source=json.loads((base/'source_check/science_20241F/native_page_audit.json').read_text(encoding='utf-8'))
hashes={Path(p['path']).name:p['sha256'] for p in source['pages']}
source_pages={**{'선택'+str(n):p for lo,hi,p in [(1,3,2),(4,7,3),(8,11,4),(12,15,5),(16,19,6),(20,23,7),(24,24,8)] for n in range(lo,hi+1)},**{'단답'+str(n):8 if n<=3 else 9 for n in range(1,8)}}
for r in rows:
    lo,hi=r['lines']; cited='\n'.join(lines[lo-1:hi])
    marker=(r['id'].replace('선택','')+'.') if r['id'].startswith('선택') else '[ 단답형'+r['id'].replace('단답','')+' ]'
    if not lines[lo-1].startswith(marker):warnings.append(r['id']+': line citation mismatch')
    score=sum(map(Decimal,re.findall(r'\(\s*(\d+(?:\.\d+)?)\s*점\s*\)',cited)))
    if score!=Decimal(str(r['score'])):warnings.append(r['id']+': score mismatch')
    p=Path(r['page'])
    if p.name!=f"p{source_pages[r['id']]:02}.png":warnings.append(r['id']+': page mapping mismatch')
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=hashes.get(p.name):warnings.append(r['id']+': source image hash mismatch')
    for key in ['given','action','solution','trap','thought','type','tier']:
        if not r.get(key):warnings.append(r['id']+': missing '+key)
report=dict(expected=expected,observed=observed,duplicates=sorted(x for x,n in Counter(observed).items() if n>1),missing=sorted(set(expected)-set(observed)),extra=sorted(set(observed)-set(expected)),warnings=warnings,source_total=str(sum(map(Decimal,re.findall(r'\(\s*(\d+(?:\.\d+)?)\s*점\s*\)',body)))),assignment_total=str(sum(Decimal(str(r['score'])) for r in rows)),existing=sum(r['status']=='assigned' for r in rows),candidates=sum(r['status']=='candidate' for r in rows),independence='author-selfcheck')
report['pass']=not any(report[k] for k in ['duplicates','missing','extra','warnings']) and Decimal(report['source_total'])==Decimal(report['assignment_total'])==100 and len(expected)==source['items']
(base/'261008_science_20241F_gate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report['pass'] else 1)
