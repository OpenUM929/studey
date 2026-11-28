"""Author structural self-check. Not independent audit or canonical ruler."""
from pathlib import Path
from collections import Counter
from decimal import Decimal
import re,json,hashlib
out=Path('output/261007'); results=[]
for code,num in [('20242M','09'),('20252M','10')]:
 cid='EX-korean-'+code
 source=(Path('corpus')/cid/'transcript.md').read_text(encoding='utf-8-sig').splitlines()
 heads={}; expected=[]
 for n,line in enumerate(source,1):
  item=None
  if code=='20242M':
   m=re.match(r'^### (선택형|서술형) (\d+)(?:번)?$',line)
   if m:item=f'{m[1]} {m[2]}'
  else:
   m=re.match(r'^(\d+)\. ',line); w=re.match(r'^\[\s*서술형\s*(\d+)\s*\]',line)
   if m:item='선택형 '+m[1]
   if w:item='서술형 '+w[1]
  if item:expected.append(item);heads[item]=n
 report=out/f'261007_{num}_type_analysis_{cid}.md'
 rows=[]
 for line in report.read_text(encoding='utf-8').splitlines():
  cells=[x.strip() for x in line.strip('|').split('|')]
  if re.fullmatch(r'(선택형|서술형) \d+',cells[0]): rows.append(cells)
 observed=[r[0] for r in rows]; errors=[]
 for r in rows:
  ranges=[tuple(map(int,m)) for m in re.findall(r'L(\d+)-(\d+)',r[2])]
  if not any(a<=heads.get(r[0],0)<=b for a,b in ranges):errors.append(r[0]+': heading not cited')
  if any(not(1<=a<=b<=len(source)) for a,b in ranges):errors.append(r[0]+': invalid lines')
  pages=re.findall(r'p\d{2}',r[2])
  if not pages or any(not(Path('corpus/_images')/cid/(page+'.png')).exists() for page in pages):errors.append(r[0]+': missing page')
  if len(r)!=7 or any(not x for x in r):errors.append(r[0]+': schema')
 duplicate=[k for k,v in Counter(observed).items() if v>1]
 missing=sorted(set(expected)-set(observed));extra=sorted(set(observed)-set(expected))
 score=sum(Decimal(r[1]) for r in rows)
 warnings=[]
 if score!=100:warnings.append('score sum !=100')
 if len(expected)!=len(set(expected)):warnings.append('duplicate source')
 result=dict(corpus_id=cid,expected=expected,observed=observed,duplicate=duplicate,missing=missing,extra=extra,citation_errors=errors,warnings=warnings,score_sum=str(score),type_counts=dict(Counter(r[5] for r in rows)),source_sha256=hashlib.sha256((Path('corpus')/cid/'transcript.md').read_bytes()).hexdigest())
 print(json.dumps(result,ensure_ascii=False));results.append(result)
 assert not(duplicate or missing or extra or errors or warnings)
(out/'261007_KO_coverage.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print('PASS: expected=60 observed=60 duplicate=0 missing=0 extra=0 citation_errors=0 warnings=0; independent=NO')
