from pathlib import Path
import json,re,collections
base=Path('output/261008')
t=Path('corpus/EX-science-20241M/transcript.md').read_text(encoding='utf-8');lines=t.splitlines();body=t.split('```text\n')[1].split('```')[0]
expected=['선택형'+x for x in re.findall(r'^(\d+)\.\s',body,re.M)]+['서술형'+x for x in re.findall(r'\[ 서술형 (\d+) \]',body)]
rows=json.loads((base/'261008_science_20241M_assignments.json').read_text(encoding='utf-8'))
observed=[r['id'] for r in rows];duplicates=[k for k,v in collections.Counter(observed).items() if v>1];missing=sorted(set(expected)-set(observed));extra=sorted(set(observed)-set(expected));warnings=[]
for r in rows:
 head=str(int(r['id'][3:]))+'. ' if r['id'].startswith('선택형') else '[ 서술형 '+r['id'][-1]+' ]'
 if not lines[r['line_start']-1].startswith(head):warnings.append(r['id']+':citation mismatch')
 if not (Path('corpus/_images/EX-science-20241M')/r['page']).is_file():warnings.append(r['id']+':page missing')
report=(base/'261008_05_type_analysis_EX-science-20241M.md').read_text(encoding='utf-8')
report_ids=re.findall(r'^\| ((?:선택형|서술형)\d+)·',report,re.M)
assert report_ids==observed
result=dict(expected=expected,observed=observed,duplicate=duplicates,missing=missing,extra=extra,warnings=warnings,score_sum=sum(r['score'] for r in rows),assigned_existing=sum(not r['type'].startswith('NEW') for r in rows),new_candidate=sum(r['type'].startswith('NEW') for r in rows),independence='author-selfcheck')
assert len(expected)==28 and not duplicates and not missing and not extra and not warnings
assert result['score_sum']==100
(base/'261008_science_classification_gate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
