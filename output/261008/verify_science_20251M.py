from pathlib import Path
from collections import Counter
from decimal import Decimal
import json,re,hashlib
base=Path('output/261008');u='EX-science-20251M'
text=(Path('corpus')/u/'transcript.md').read_text(encoding='utf-8');lines=text.splitlines();body=text.split('```')[1]
starts=[(i,l) for i,l in enumerate(lines,1) if i<text.splitlines().index('```')+1 and l.startswith(('그림','다음은','표는','지표면','A~D','[ 서술형'))]
declared=int(re.search(r'선택형\s*(\d+)\s*문항',body)[1])
expected=['선택'+str(i+1) if i<declared else '서술'+re.search(r'서술형\s*(\d+)',l)[1] for i,(_,l) in enumerate(starts)]
source=json.loads((base/'source_check/science_20251M/refinement_evidence.json').read_text(encoding='utf-8'))
rows=json.loads((base/'261008_science_20251M_assignments.json').read_text(encoding='utf-8'));observed=[r['id'] for r in rows];warnings=[]
frozen={r['id']:r for r in source['items']};hashes={p['path'].replace('\\','/'):p['sha256'] for p in source['pages']}
for r in rows:
    lo,hi=r['lines'];original=frozen.get(r['id'])
    if not original or original['lines']!=r['lines'] or not lines[lo-1]==original['stem']:warnings.append(r['id']+': source citation mismatch')
    if Path(r['page']).name!=original['page']:warnings.append(r['id']+': page mismatch')
    page=Path(r['page'])
    if not page.exists() or hashlib.sha256(page.read_bytes()).hexdigest()!=hashes.get(r['page']):warnings.append(r['id']+': image hash mismatch')
    score=sum(map(Decimal,re.findall(r'\[\s*(\d+(?:\.\d+)?)\s*점\s*\]','\n'.join(lines[lo-1:hi]))))
    if score!=Decimal(str(r['score'])):warnings.append(r['id']+': score mismatch')
    for key in ['type','given','action','solution','trap','thought','tier']:
        if not r.get(key):warnings.append(r['id']+': missing '+key)
report=dict(expected=expected,observed=observed,duplicates=sorted(k for k,n in Counter(observed).items() if n>1),missing=sorted(set(expected)-set(observed)),extra=sorted(set(observed)-set(expected)),warnings=warnings,source_total=str(sum(map(Decimal,re.findall(r'\[\s*(\d+(?:\.\d+)?)\s*점\s*\]',body)))),assignment_total=str(sum(Decimal(str(r['score'])) for r in rows)),existing=sum(r['status']=='assigned' for r in rows),candidates=sum(r['status']=='candidate' for r in rows),independence='author-selfcheck')
report['pass']=not any(report[k] for k in ['duplicates','missing','extra','warnings']) and Decimal(report['source_total'])==Decimal(report['assignment_total'])==100 and len(expected)==declared+int(re.search(r'서답형\s*(\d+)\s*문항',body)[1])
(base/'261008_science_20251M_gate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if report['pass'] else 1)
