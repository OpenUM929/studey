from pathlib import Path
from collections import Counter
from decimal import Decimal
import re,json,hashlib
b=Path('output/261008');u='EX-history-20241M'
s=(Path('corpus')/u/'transcript.md').read_text(encoding='utf8');body=s.split('## 261008 원본대조')[0];lines=body.splitlines()
stems=[(i,l) for i,l in enumerate(lines,1) if re.search(r'\[\s*(?:총\s*)?\d+(?:\.\d+)?\s*점\s*\]',l) and (l.startswith('다음') or l.startswith('‘㉠') or l.startswith('‘㉡') or l.startswith('[ 서술형'))]
expected=[];mc=0
for i,l in stems:
 m=re.match(r'\[ 서술형(\d+) ',l)
 if m:expected.append('서술'+m[1])
 else:mc+=1;expected.append('선택'+str(mc))
rows=json.loads((b/'261008_history_20241M_assignments.json').read_text(encoding='utf8'));src=json.loads((b/'source_check/history_20241M/refinement_evidence.json').read_text(encoding='utf8'))
observed=[r['id'] for r in rows];warnings=[];frozen={r['id']:r for r in src['items']};hashes={r['path']:r['sha256'] for r in src['pages']}
for r in rows:
 f=frozen.get(r['id']);lo,hi=r['lines']
 if not f or f['lines']!=r['lines'] or lines[lo-1]!=f['stem']:warnings.append(r['id']+': citation mismatch')
 if Path(r['page_path']).name!=f['page']:warnings.append(r['id']+': wrong page')
 p=Path(r['page_path'])
 if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=hashes.get(r['page_path']):warnings.append(r['id']+': page hash mismatch')
 score=Decimal(re.search(r'\[\s*(?:총\s*)?(\d+(?:\.\d+)?)\s*점\s*\]',lines[lo-1])[1])
 if score!=Decimal(str(r['score'])):warnings.append(r['id']+': score mismatch')
 for k in ['given','action','solution','trap','thought','type','tier']:
  if not r.get(k):warnings.append(r['id']+': missing '+k)
declared=re.search(r'◑ 총 \d+쪽, 선택형 (\d+)문항, 서술형 (\d+)문항',body);assert declared
report=dict(expected=expected,observed=observed,duplicates=[k for k,n in Counter(observed).items() if n>1],missing=sorted(set(expected)-set(observed)),extra=sorted(set(observed)-set(expected)),warnings=warnings,declared_total=sum(map(int,declared.groups())),observed_total=len(observed),score_total=str(sum(Decimal(str(r['score'])) for r in rows)),page_count=len(hashes),classification_status='proposal',independence='author-selfcheck',type_counts=dict(Counter(r['type'].split('×')[0] for r in rows)),answer_verification_gaps=['선택22 학교키⑤ 확인, 직무경계 근거 미결','서술1~4 공식 한국사 채점키 없음'],source_wording_cautions=['선택20 합격자 내부 분포는 비합격자 대비 인과효과 증거 아님'])
report['pass']=not any(report[k] for k in ['duplicates','missing','extra','warnings']) and len(expected)==report['declared_total']==len(observed) and Decimal(report['score_total'])==100 and len(hashes)==7
(b/'261008_history_20241M_gate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if report['pass'] else 1)
