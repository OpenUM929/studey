from pathlib import Path
import re,json,sys,shutil,hashlib
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-history-20241F';unit=Path('corpus')/u;b=Path('output/261008/source_check/history_20241F');p=unit/'transcript.md';before=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본대조' not in s
starts=[i for i,l in enumerate(ls,1) if re.search(r'\[[^\]\n]*점\s*\]',l) and not l.startswith(('⑴','⑵','⑶','|','-'))];assert len(starts)==26
items=[]
for j,lo in enumerate(starts):
 n=j+1 if j<21 else j-20;id=('선택' if j<21 else '단답')+str(n);hi=starts[j+1]-1 if j<25 else next(i for i,l in enumerate(ls,1) if l.startswith('● 수고'));label=re.search(r'\[[^\]\n]*점\s*\]',ls[lo-1])[0];score=float(re.search(r'총\s*(\d+(?:\.\d+)?)\s*점',label)[1] if '총' in label else re.search(r'(\d+(?:\.\d+)?)\s*점',label)[1]);page=(2 if n<=5 else 3 if n<=10 else 4 if n<=14 else 5 if n<=18 else 6) if j<21 else 7
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],score=score,page=f'p{page:02}.png',shared_lines=[81,84] if j<21 and n in (4,5) else []))
assert round(sum(r['score'] for r in items),6)==100
shared=next(i for i,l in enumerate(ls,1) if l.startswith('[4-5]'))
for r in items:
 if r['shared_lines']:r['shared_lines']=[shared,shared+3]
ann='''
## 261008 원본대조
사용자 직접정제 우선 지시 적용. 메인 루프 Codex/OMX gpt-6-astra가 실물7면=표지1+본문6을 전수대조했다. 선택1~21/서답형(단답)1~5 번호를 원본순서로 복원했다. 원본 선택80점+단답20점=100점. 각 단답4점(단답1은1+1+2,나머지2+2). 기존 37배점표식은 소문항 중복 포함이다.
- 선택2 p02: (가)→(나) 관제변화. 중서문하성·상서성→첨의부,중추원→밀직사,6부→4사. (나)시기를 묻는다.
- 선택4·5 p02: 동일사료의㉠/㉡ 제도를 각각 묻는다. ㉠ 의정부심의→왕결재,㉡의정부서무를6조에분리·6조정치력강화. 서로 다른 자료인 것으로 분할하지 않는다.
- 선택10 p03: 비석 사진과 『논어』 위정편14장의 구절 재구성·성균관 설치 설명. 비석의 왕명은 빈칸㉠이다.
- 선택12 p04: 순조~철종 연간 가문별 비변사 고위관직 역임자수,총285명. 안동김씨37,대구서씨19,풍양조씨17,연안이씨17,풍산홍씨12,반남박씨12,기타성씨171. 원형분포이며 시계열 그래프가 아니다.
- 선택14 p04: 거조사와 송광사 위치 및 사진을 담은 방송화면. '(가)이/가 결사운동을 시작한 거조사에 이어 알아볼 곳은 송광사입니다. 이곳은 그가 수선사결사를 이끌며 입적할 때까지 활동한 사찰입니다.'
- 선택16 p05: '(가) 당시 활동한 주요 의병장' 지도. 유정:승병을 이끌고 평양성전투 등에서 왜군격퇴. 조헌:금산에서700여 의병을 이끌고 왜군과 전투. 곽재우:홍의장군,의령 등에서 왜군에 피해. 지도 지명은 평양·한성·금산·의령이다.
- 선택21 p06: 사진 선지의 명칭도 원본에 인쇄되어 있다. ①봉정사극락전②소수서원③월정사팔각구층석탑④부석사소조여래좌상⑤혜허의수월관음도.
- 단답1 p07: 3사로 묶인 세 상자:㉠관리비리감찰,㉡국왕정치비판,㉢학술·경연담당. 각 빈칸1·1·2점.
- 단답5 p07: 『무예도보통지』 기마무예 그림과 이덕무·박제가/백동수의 소속기구 두 빈칸. 본문 내용 보존되어 재전사하지 않는다.
- 본문하단은 실제[6-1]~[6-6]이며 기존텍스트 반복[6-4]는 변환잔재. 단답유의사항 '명시된 경우 외 부분점수 없음',흑색/청색펜·정자체를 보존한다.

| ID | 기존본문줄 | 원본페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
a='\n'.join(s.rstrip('\n').split('\n')[-3:]);assert s.count(a)==1;patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(before)
pages=[]
for f in sorted(b.glob('p[0-9][0-9].png')):
 t=Path('corpus/_images')/u/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==7
patch(str(unit/'meta.yml'),[('pages: 6','pages: 7 # 표지1+본문6 실측'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow PNG"'),('transcribed_at: 2026-09-02','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';before=p.read_bytes();s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t26ID/7면/100점\ttranscribed\ttranscript.md 261008원본대조; p01~07.png\t사용자 직접정제 지시; 기존본문보존·관제도/통계/지도/단답빈칸 보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-history-20241F_intake_audit.md').write_text('# EX-history-20241F 정합성 대조\n메인 루프 Codex/OMX gpt-6-astra author-selfcheck PASS,독립감사 아님.\n선택21+단답5=26,80+20=100점,원본7면. 공통자료4~5,관제변화도,가문분포표,방송사진/의병장지도,단답3사상자 복원. 단답1의1+1+2와 나머지2+2 부분점수 보존.15bindata이미지와 원본페이지 대조. 유형판단 없는 사실보완;기존본문/원장prefix 보존.\n근거 output/261008/source_check/history_20241F/refinement_evidence.json.\n',encoding='utf8')
print('author intake PASS: 26 IDs, 100 points, 7 pages; shared',shared)
