from pathlib import Path
import re,json,sys,shutil,hashlib,ast,io,contextlib
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-info-20252F';unit=Path('corpus')/u;b=Path('output/261008/source_check/info_20252F');p=unit/'transcript.md';before=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본대조' not in s
start=next(i for i,l in enumerate(ls,1) if l=='### 선택형 문항');end=next(i for i,l in enumerate(ls,1) if l.startswith('## 사실 기록'))
starts=[]
for i,l in enumerate(ls,1):
 if not start<i<end:continue
 m=re.match(r'(\d+)\. ',l)
 if m:starts.append(('선택'+m[1],i))
 m=re.match(r'\[단답형(\d+)\]',l)
 if m:starts.append(('단답'+m[1],i))
assert len(starts)==25
items=[];runs=[]
for j,(id,lo) in enumerate(starts):
 hi=starts[j+1][1]-1 if j+1<len(starts) else end-1;text='\n'.join(ls[lo-1:hi]);score=float(re.search(r'\[(\d+(?:\.\d+)?)점\]',text)[1]);n=int(re.search(r'\d+',id)[0]);page=(2 if n<=9 else 3 if n<=17 else 4) if id.startswith('선택') else 4
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],score=score,page=f'p{page:02}.png'))
 code=re.findall(r'```\n(.*?)\n```',text,re.S)
 if code:
  assert len(code)==1;tree=ast.parse(code[0]);assert not any(isinstance(x,(ast.Import,ast.ImportFrom,ast.With,ast.AsyncWith)) for x in ast.walk(tree));buf=io.StringIO()
  # Reviewed exam snippets contain only bounded loops, recursion and local data.
  with contextlib.redirect_stdout(buf):exec(compile(tree,id,'exec'),{})
  runs.append(dict(id=id,code=code[0],output=buf.getvalue(),code_sha256=hashlib.sha256(code[0].encode()).hexdigest()))
assert sum(r['score'] for r in items)==100;assert len(runs)==22
ann='''
## 261008 원본대조
사용자 직접정제 지시 적용. 메인 루프 Codex/OMX gpt-6-astra가 원본4면=표지1+본문3을 전수대조했다. 코드본문은 원본과 일치하여 재전사하지 않았다.
- 실제코드블록22개(선택형15+단답형7),개념선택3개(선택3·5·7). 기존 사실메모의 '코드박스25건'은 코드없는문항까지 포함한 오류다.
- 단답5의 else는 if와 같은 들여쓰기(8칸)의 **if-else**다. 기존메모의 'for-else/안쪽for와같은단계'는 부정확하다. 코드본문자체는 올바르게 복원되어 있었다.
- 본문쪽수는 p02/p03/p04에서 [전체3면중1/2/3면]으로 실제렌더되며, 기존변환텍스트의모두1면표시는페이지필드변환잔재다.
- 선택8은3칸단위들여쓰기지만 같은블록의단계가일관되어 있다. 임의로원문공백을 바꾸지 않는다.
| ID | 기존본문줄 | 원본페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(before)
pages=[]
for f in sorted(b.glob('p*.png')):
 t=Path('corpus/_images')/u/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==4
patch(str(unit/'meta.yml'),[('pages: null                # .hwp 원본 — 페이지 렌더 없음 (문서 자체 표기: 전체 3면)','pages: 4                   # 표지1+본문3, 원본 렌더 실측'),('render_dpi: null           # PNG 렌더 미실시 — bindata JPG 1건만 보존','render_dpi: 160            # 원본4면 전수대조'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow PNG"'),('transcribed_at: 2026-08-26','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];before=p.read_bytes();patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t25ID/4면/22코드블록\ttranscribed\ttranscript.md 261008원본대조; p01~04.png\t사용자 직접정제 지시; 코드본문보존, 페이지등록·단답5 if-else 사실메모보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,code_blocks=22,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('output/261008/info_20252F_execution_selfcheck.json').write_text(json.dumps(dict(runs=runs,code_count=22,independence='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-info-20252F_intake_audit.md').write_text('# EX-info-20252F 정합성 대조\n메인루프 Codex/OMX gpt-6-astra, author-selfcheck PASS. 독립감사 아님.\n선택18+단답7=25,배점100,물리4면,코드블록22+개념문항3. 원본전수페이지와들여쓰기를대조. 코드본문수정없음;기존사실메모의단답5 for-else오류와코드개수오류를append보완. 유형누출없이정제.\n근거 output/261008/source_check/info_20252F/refinement_evidence.json.\n',encoding='utf8')
print(json.dumps([(r['id'],r['output']) for r in runs],ensure_ascii=False))
