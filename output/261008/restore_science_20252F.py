from pathlib import Path
import sys,re,json,hashlib,shutil
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-science-20252F';b=Path('output/261008/source_check/science_20252F');unit=Path('corpus')/u;p=unit/'transcript.md';old=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본 보완' not in s
prefixes=['그림과 같이 자석','그림은 발전기의','다음은 전자기','그림 (가) ~ (다)는 각각 화력','그림 (가), (나)는 태양광','그림은 수소 연료','다음은 물질 변화','그림 (가)는 발열팩','다음은','표는 같은 온도','자료에 대한 설명','| (나) 10 mL 와 A','그림은 생태계 (가)']
starts=[];last=0
for i,pre in enumerate(prefixes,1):
 hits=[j for j,l in enumerate(ls,1) if j>last and l.startswith(pre)];assert hits,(i,pre)
 last=hits[0];starts.append(('선택'+str(i),last))
for i in range(14,25):
 hits=[j for j,l in enumerate(ls,1) if l.startswith(str(i)+'. ')];assert len(hits)==1;starts.append(('선택'+str(i),hits[0]))
for i in range(1,10):
 hits=[j for j,l in enumerate(ls,1) if l.startswith(f'[ 단답형{i} ]')];assert len(hits)==1;starts.append(('단답'+str(i),hits[0]))
items=[]
for j,(id,lo) in enumerate(starts):
 hi=starts[j+1][1]-1 if j+1<len(starts) else next(k for k,l in enumerate(ls,1) if k>lo and l=='```')-1
 score=sum(map(float,re.findall(r'\[\s*(\d+(?:\.\d+)?)\s*점\s*\]','\n'.join(ls[lo-1:hi]))))
 n=int(re.search(r'\d+',id)[0]);page=(2 if n<=4 else 3 if n<=8 else 4 if n<=13 else 5 if n<=17 else 6 if n<=21 else 7) if id.startswith('선택') else (7 if n<=3 else 8)
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],page=f'p{page:02}.png',score=score))
assert round(sum(r['score'] for r in items),4)==100,(sum(r['score'] for r in items),items)
ann='''
## 261008 원본 보완
메인 루프(Codex/OMX gpt-6-astra), 사용자 직접정제 우선지시 적용. 원본8면=표지1+본문7 전수대조. 아래는 관측만 기록하며 정답·유형판단은 넣지 않는다. 자동번호·수식·도표의 유실을 보완하고 이전본문은 보존한다.
| ID | 기존본문 줄 | 실제페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
ann+='''

### 식·도표 정보
- 선택1 p02: 자석S왼쪽/N오른쪽,운동오른쪽;코일저항a위/b아래;P왼쪽/Q오른쪽등거리. 코일감김방향은원본그림참조.
- 선택2 p02: θ는자기장과도선면사이각. ㄱθ45°시전류a→b→c;ㄴθ90°밝기최대;ㄷ45°→225°방향2번바뀜. 회전방향은그림화살표기준.
- 선택3 p02: 다이오드n위/p아래,분기a저항/b다이오드. 기준전류그래프양봉우리후음봉우리. 보기①양만,②음만,③0,④양두번,⑤음후양. 전류정의와회로방향은그림참조.
- 선택6 p03: H⁺이동㉠왼쪽/㉡오른쪽;외부(가)오른쪽/(나)왼쪽. A는오른쪽생성액체.
- 선택7 p03: 학생A응고방출,학생B승화주위온도상승,학생C질산암모늄용해발열이라는발언이다.
- 선택9 p04: X/Y는HCl/NaOH. KNO₃에적신푸른리트머스에X실. ㄱX=NaOH;ㄴX금속과반응H₂발생;ㄷY로바꾸면양극쪽붉음.
- 선택10 p04: HCl부피30/50/60,NaOH70/50/40;온도24.5/25/t;생성H₂O4.5N/5N/빈칸. ㄱt<24.5;ㄴ가+나염기성;ㄷ같은부피전체이온수HCl=NaOH1.5배.
- 선택11·12 공유자료 p04: A는HBr또는KOH. HBr→H⁺+Br⁻,KOH→K⁺+OH⁻. HCl/NaOH/A부피·단위부피당이온수비: 가10/20/0·2:3:5,나20/10/0·3:5:8,다5/10/5·2:3:5. ㄱ다중성;ㄴ가/나최다이온같음;ㄷA=HBr. 선택12는나10mL+A10mL혼합후Cl⁻수/전체이온수. 보기2/13,2/7,4/17,4/7,1/2.
- 선택14 p05: 태양20000중19800은A유입전빠져나감. A열㉠/사체배설80,B열9/사체배설㉡,C열3/사체배설1. A→B는B→C의5배. ㉮는사체·배설물줄.
- 선택15 p05: 1차소비자일시감소. B에서1차소비자개체수만변함. ㄷ의비는1차소비자개체수/생산자개체수, A때가C때보다크다는진술.
- 선택16 p05: ㉮병원체성분,표지항체㉠,T선㉡,C선㉢. 원본의고정항체결합배치는페이지참조.
- 선택19 p06: 태양100,반사㉠,대기흡수23,지표흡수47;지표복사A중직접우주12·대기흡수133;대기하향복사B,우주총복사70.
- 선택21 p06: A는1996년음편차주기,B는1997~98년양편차주기. 음영값은-4~-2쪽,밝은등치선은양수. 원천그래프는표층수온편차이며깊이아님.
- 선택22 p07: x구름양%,y높이km;A파란선은상층구름적고B분홍선은14km부근많음. ㄱA엘니뇨;ㄴ서태평양상승A>B;ㄷ인도네시아강수A<B.
- 단답1~3 공유 p07: HCl20mL고정,NaOH총부피10/15/20/40. (H⁺또는OH⁻수)/Na⁺수=a/b/0/c. 단답1a,2b,3c요구.
- 단답4~5 공유 p08: 공기중68%,기타7%,바퀴㉠%;전기차효율기존3배,바퀴30kJ,투입에너지요구.
- 단답7~8 공유 p08: A실선최대는B점선최대보다늦다. 구간I는A최대시점부터B최소시점까지. 위상도x포식자수/y피식자수,화살표시계방향;㉠좌상,㉡우상,㉢우하,㉣좌하. 두축시간그림을같이본다.
- 단답9 p08: 30N~30S태평양지도,북반구화살표남서향/남반구북서향. 바람의이름을정확히쓰라는발문보존.

### EQED75개 원천 제어문자열
'''
eq=json.loads((b/'equations.json').read_text(encoding='utf8'));assert len(eq)==75;ann+='\n'.join(f'- EQ{i:03}: `{e.strip()}`' for i,e in enumerate(eq,1))
a=s.rstrip('\n').split('\n')[-1];assert a=='```';# use unique suffix including empty EQED appendix
anchor='변환 공란 수식은 HWP EQED 원문 문자열로 보존한다. 표·그래픽 내부 위치 판정은 하지 않는다.\n\n```text\n\n```'
patch(str(p),[(anchor,anchor+'\n'+ann)]);assert p.read_bytes().startswith(old)
pages=[];dst=Path('corpus/_images')/u
for f in sorted(b.glob('p*.png')):
 t=dst/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==8
patch(str(unit/'meta.yml'),[('pages: 7','pages: 8'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow PNG"'),('transcribed_at: 2026-08-27','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];before=p.read_bytes();patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t33ID/8면/75수식\ttranscribed\ttranscript.md 261008보완; p01~08.png\t사용자 직접정제 우선지시; 기존본문보존, 표·축·식·공유자료 보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,equations=75,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-science-20252F_intake_audit.md').write_text('# EX-science-20252F 정합성 대조\n메인 루프 Codex/OMX gpt-6-astra; author-selfcheck PASS,독립감사 아님.\n원본8면=표지1+본문7,선택24+단답9=33,배점100,수식75원천레코드 추출. 기존빈EQED부록은보존하고 실제75개와표·축·기호·공유자료를append. 이미지8면 전수대조. 근거 output/261008/source_check/science_20252F/refinement_evidence.json.\n',encoding='utf8')
print('RESTORED33/8pages/75equations/100points; prefixes preserved')
