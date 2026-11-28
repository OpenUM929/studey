from pathlib import Path
import re,json,sys,shutil,hashlib
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-history-20251M';unit=Path('corpus')/u;b=Path('output/261008/source_check/history_20251M');p=unit/'transcript.md';before=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본대조' not in s
starts=[i for i,l in enumerate(ls,1) if l.startswith('다음') or l.startswith('[ 서술형')];assert len(starts)==29
items=[]
for j,lo in enumerate(starts):
 n=j+1 if j<25 else j-24;id=('선택' if j<25 else '서술')+str(n);hi=starts[j+1]-1 if j<28 else next(i for i,l in enumerate(ls,1) if l.startswith('● 수고'));text='\n'.join(ls[lo-1:hi]);label=re.search(r'\[[^\]\n]*점\s*\]',text)[0];score=float(re.search(r'총\s*(\d+(?:\.\d+)?)\s*점',label)[1] if '총' in label else re.search(r'(\d+(?:\.\d+)?)\s*점',label)[1]);page=(2+(n-1)//4) if j<25 else 9
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],score=score,page=f'p{page:02}.png'))
assert round(sum(r['score'] for r in items),6)==100
ann='''
## 261008 원본대조
사용자 미완료 직접정제 우선 지시 적용. Codex/OMX gpt-6-astra 메인 루프가 실물9면=표지1+본문8을 전수 대조했다. 기존 전사내용은 보존한다. 원본 선택1~25의 번호를 순서대로 복원한다. 기존 하단 '전체8면중1면' 반복은 필드 변환 잔재이며 실제 본문 p02~09는1~8면이다.
- 선택1 p02: (가)뗀석기 사진,(나)빗살무늬 토기,(다)청동검,(라)철제 도구 여러 점. '사용하는 처음 시기'라는 한정을 보존한다. 국가/시대 판단은 추가하지 않는다.
- 선택3 p02: 지도 (가)는 백두산 북쪽 내륙,(나)는 그 남서쪽. A는 한반도 남부 서쪽,B는 동남부 북쪽,C는 동남부 해안 쪽. 선우/수아를 이 표지에 짝짓는 5개 선지다.
- 선택4 p02: 적성비 사진과 유물명·내용 설명. 질문 대상은 국가(가)이고 특정 국왕이 아니다.
- 선택10 p04: 고려 지방제도 지도. 양계(북계·동계),5도(서해도·교주도·양광도·전라도·경상도),개경,3경과12목을 범례로 구분한다. 초기/후기3경 위치 표기와 '3경의 위치를 두고 여러 의견이 있음' 주석이 있다.
- 선택14 p05·17 p06: 두 사료 사이 아래방향 화살표와 빈 시기(가). 각각 '옳지 않은 것' 1개/'옳은 것 두 개'를 요구한다.
- 선택15 발문은 본문 두 줄이며 '두 개(답2개)'는 다음 줄에 있다. 선택2·15·17은 복수2개,선택1·6·7·8·9·10·16·24·25는 <보기> 합답이다.
- 선택18 p06: (가)/(나) 두 초상과 '주요 가르침' 두 설명을 대응시킨다. 사진명은 인쇄되지 않아 인물명을 전사에 추정 삽입하지 않는다.
- 선택20 p06: 초대장 안 강연순서표는 최승로(가),최충(나),이제현(다),이색(라),정몽주(마) 순이다. 원문 표지 마지막은 (마)이며 기존 변환문 ㈒와 대응한다.
- 선택22 p07: 한국사 온라인클래스 질문·답변 화면,법전(가)의 6전 구성과 서거정 서문 설명. 요구는 '제작하기 시작한 왕'이다.
- 선택25 p08: 박물관 전시 안내의 주제/내용 표,지방행정·군사·교통통신·교육과 (가)~(라). 기존 텍스트에 내용이 보존되어 재전사하지 않는다.
- 서술1~4 p09: 각10점. 서술1/4는 '두 가지만',각5점; 서술2 가3+나3+다4; 서술3 가·나 각5점. 검은펜·정자체 규정이다. 서술2 줄바꿈 때문에 배점이 별도 줄에 있으며 누락되지 않도록 문항범위에 포함한다.

| ID | 기존본문줄 | 원본페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
a='\n'.join(s.rstrip('\n').split('\n')[-3:]);assert s.count(a)==1;patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(before)
pages=[]
for f in sorted(b.glob('p[0-9][0-9].png')):
 t=Path('corpus/_images')/u/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==9
patch(str(unit/'meta.yml'),[('pages: 8','pages: 9 # 표지1+본문8 실측'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow PNG"'),('transcribed_at: 2026-09-02','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';before=p.read_bytes();s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t29ID/9면/100점\ttranscribed\ttranscript.md 261008원본대조; p01~09.png\t사용자 직접정제 지시; 기존본문보존·페이지 및 그림표지 보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-history-20251M_intake_audit.md').write_text('# EX-history-20251M 정합성 대조\n메인 루프 Codex/OMX gpt-6-astra, author-selfcheck PASS. 독립감사 아님.\n선택25+서술4=29,60+40=100,실물9면=표지1+본문8. 선택15와서술2 줄바꿈 발문·배점 포함. 유물/지도/초상/표/시기화살표 대조 완료. 기존14bindata중 비참조3개는 보존하고 원본 전페이지로 누락 여부 대조. 유형 누출 없는 사실 보완이며 기존본문/원장prefix 유지.\n근거 output/261008/source_check/history_20251M/refinement_evidence.json.\n',encoding='utf8')
print('author intake PASS: 29 IDs, 100 points, 9 pages; independent audit not run')
