from pathlib import Path
from collections import Counter
from decimal import Decimal
import re,json,hashlib
b=Path('output/261008');u='EX-info-20252F'
s=(Path('corpus')/u/'transcript.md').read_text(encoding='utf8');body=s.split('## 261008 원본대조')[0];lines=body.splitlines();body_start=next(i for i,l in enumerate(lines) if l=='### 선택형 문항')
expected=[]
for line in lines[body_start:]:
 m=re.match(r'(\d+)\. ',line)
 if m:expected.append('선택'+m[1])
 m=re.match(r'(?:\*\*)?\[단답형(\d+)\]',line)
 if m:expected.append('단답'+m[1])
rows=json.loads((b/'261008_info_20252F_assignments.json').read_text(encoding='utf8'));src=json.loads((b/'source_check/info_20252F/refinement_evidence.json').read_text(encoding='utf8'))
observed=[r['id'] for r in rows];warnings=[];frozen={r['id']:r for r in src['items']};hashes={r['path']:r['sha256'] for r in src['pages']}
for r in rows:
 f=frozen.get(r['id']);lo,hi=r['lines']
 if not f or f['lines']!=r['lines'] or lines[lo-1]!=f['stem']:warnings.append(r['id']+': citation mismatch')
 if Path(r['page_path']).name!=f['page']:warnings.append(r['id']+': wrong page')
 p=Path(r['page_path'])
 if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=hashes.get(r['page_path']):warnings.append(r['id']+': page hash mismatch')
 score=sum(map(Decimal,re.findall(r'\[(\d+(?:\.\d+)?)점\]','\n'.join(lines[lo-1:hi]))))
 if score!=Decimal(str(r['score'])):warnings.append(r['id']+': score mismatch')
 for k in ['given','action','solution','trap','thought','type','tier']:
  if not r.get(k):warnings.append(r['id']+': missing '+k)
declared=re.search(r'선택형\(\s*(\d+)\s*\)문항, 서답형\(\s*(\d+)\s*\)문항',body)
assert declared
report=dict(expected=expected,observed=observed,duplicates=[k for k,n in Counter(observed).items() if n>1],missing=sorted(set(expected)-set(observed)),extra=sorted(set(observed)-set(expected)),warnings=warnings,declared_total=sum(map(int,declared.groups())),observed_total=len(observed),score_total=str(sum(Decimal(str(r['score'])) for r in rows)),page_count=len(hashes),classification_status='proposal',independence='author-selfcheck',answer_verification_gaps=[],source_wording_cautions=[])
report['pass']=not any(report[k] for k in ['duplicates','missing','extra','warnings']) and len(expected)==report['declared_total']==len(observed) and Decimal(report['score_total'])==100 and len(hashes)==4
(b/'261008_info_20252F_gate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if report['pass'] else 1)
