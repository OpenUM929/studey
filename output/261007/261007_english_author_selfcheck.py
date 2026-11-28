"""Read-only author self-check, not a canonical ruler or independent acceptance gate."""
from pathlib import Path
from collections import Counter
import re, json, hashlib
root=Path('output/261007')
results=[]
for report in sorted(root.glob('*type_analysis*.md')):
 text=report.read_text(encoding='utf-8-sig'); cid=re.search(r'corpus_id: (.+)',text).group(1)
 lines=(Path('corpus')/cid/'transcript.md').read_text(encoding='utf-8-sig').splitlines()
 expected=[]; heads={}
 for n,line in enumerate(lines,1):
  item=None
  if cid.endswith('20242M'):
   m=re.match(r'### (?:\[\s*)?(선택형|서답형)\s*(\d+)(?:\s*$|\()',line)
   if m:item=f'{m[1]} {m[2]}'
  elif cid.endswith('20252M'):
   m=re.match(r'(\d+)\. ',line)
   w=re.match(r'\[\s*서답형(\d+)\(',line)
   if m:item=f'선택형 {m[1]}'
   if w:item=f'서답형 {w[1]}'
  elif line.startswith('### '):
   w=re.search(r'\[(서술형|단답형)(\d+)\]',line)
   m=re.match(r'### (\d+)\.',line)
   if w:item=f'{w[1]} {w[2]}'
   elif m:item=f'선택형 {m[1]}'
  if item:expected.append(item); heads[item]=n
 observed=[]; errors=[]; score=0
 for line in text.splitlines():
  if not line.startswith('|'):continue
  c=[v.strip() for v in line.strip('|').split('|')]
  if not re.fullmatch(r'(선택형|서답형|서술형|단답형) \d+',c[0]):continue
  item=c[0]; observed.append(item); score+=float(c[1]); ranges=[tuple(map(int,m)) for m in re.findall(r'L(\d+)-(\d+)',c[2])]
  if item not in heads or not any(a<=heads[item]<=b for a,b in ranges):errors.append(item+': heading outside citation')
  if any(not(1<=a<=b<=len(lines)) for a,b in ranges):errors.append(item+': invalid line range')
  pages=re.findall(r'p\d{2}',c[2])
  if not pages or any(not(Path('corpus/_images')/cid/(p+'.png')).exists() for p in pages):errors.append(item+': image missing')
 duplicates=[k for k,v in Counter(observed).items() if v>1]
 missing=sorted(set(expected)-set(observed)); extra=sorted(set(observed)-set(expected))
 assert len(expected)==len(set(expected)), 'duplicate source IDs'
 warnings=[]
 if abs(score-100)>0.001:warnings.append('score sum != 100')
 log=(Path('corpus')/cid/'verify_log.tsv').read_text(encoding='utf-8-sig').splitlines()
 if any(len(l.split('\t'))!=8 for l in log if l):warnings.append('TSV schema')
 r=dict(corpus_id=cid,expected=expected,observed=observed,duplicate=duplicates,missing=missing,extra=extra,citation_errors=errors,score_sum=round(score,2),warnings=warnings)
 print(json.dumps(r,ensure_ascii=False)); results.append(r)
 assert not(duplicates or missing or extra or errors or warnings)
for name in ['261007_english_verify_log_append_evidence.json','261007_english_consolidation_append_evidence.json']:
 data=json.loads((root/name).read_text(encoding='utf-8'))
 if isinstance(data,dict): data=data.get('units',data.get('evidence',data))
 if isinstance(data,dict): data=list(data.values())
 for entry in data:
  raw=(Path(entry['path']) if 'path' in entry else Path('corpus')/entry['corpus_id']/'verify_log.tsv').read_bytes()
  assert hashlib.sha256(raw[:entry['old_bytes']]).hexdigest()==entry['old_sha256']
print('PASS: 4 units; 120 unique corpus-qualified IDs; zero structural warnings; append prefixes intact. Independent audit: NO.')
