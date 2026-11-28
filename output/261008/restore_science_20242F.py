from pathlib import Path
import sys,re,json,hashlib,shutil
sys.path.insert(0,'tools')
from textpatch import patch,read
u='EX-science-20242F'; base=Path('output/261008/source_check/science_20242F'); unit=Path('corpus')/u
p=unit/'transcript.md'; before=p.read_bytes();s=read(str(p))[0];lines=s.splitlines()
assert '## 261008 원본 대조 보완' not in s
starts=[]
for i,l in enumerate(lines,1):
 m=re.match(r'\*\*(\d+)\.\*\*',l)
 if m:starts.append(('선택'+m[1],i))
 m=re.match(r'(?:\*\*)?\[단답형(\d+)\]',l)
 if m:starts.append(('단답'+m[1],i))
assert len(starts)==32
shared=next(i for i,l in enumerate(lines,1) if l.startswith('**[단답형3-4]'))
items=[]
for j,(id,lo) in enumerate(starts):
 hi=starts[j+1][1]-1 if j+1<len(starts) else next(i for i,l in enumerate(lines,1) if l.startswith('## 전사 무결성 메모'))-1
 scores=re.findall(r'\((\d+(?:\.\d+)?)점\)','\n'.join(lines[lo-1:hi]));assert len(scores)==1,(id,scores)
 n=int(re.search(r'\d+',id)[0]);page=(2 if n<=5 else 3 if n<=9 else 4 if n<=13 else 5 if n<=18 else 6 if n<=23 else 7) if id.startswith('선택') else (7 if n<=4 else 8)
 items.append(dict(id=id,lines=[lo,hi],stem=lines[lo-1],score=float(scores[0]),page=f'p{page:02}.png',shared_lines=[shared,starts[26][1]-1] if id in ['단답3','단답4'] else []))
assert sum(x['score'] for x in items)==100
ann='''
## 261008 원본 대조 보완
작성: 메인 루프(Codex/OMX gpt-6-astra). 사용자의 이번 작업 직접 정제 지시 적용. 기존 전사와 이력은 보존하고 아래 관측으로 과거 추정·유실 표시를 보완한다. 유형·정답 판단은 포함하지 않는다.
HWP CreatePageImage 실측8면=표지1+본문7. 표지 총7쪽은 본문수다. 기존의 물리7면·하단 전면7-4라는 추정은 실제 p02~p08의 [7-1]~[7-7]과 다르다. 아래 링크는 모두 실제160dpi 페이지다.

| ID | 기존본문 줄 | 원본 페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
ann+='''

### 유실·오독 보완
- 선택1 p02: 질량 m인 입자와 반입자, ㄷ의 원문 방출에너지 mc². 계수2는 인쇄되지 않았다.
- 선택2 p02: ¹₁H 2개, ⁴₂He. 원문의 2개를 고치지 않는다.
- 선택6 p03: ㉠ 화살표는 외부도선에서 왼쪽→오른쪽. B쪽 배출구 H₂O. 원문 ㄷ 「양극에서는 수소의 환원 반응이 일어난다」.
- 선택7 p03: NaOH,NaCl,Cl⁻,CaCO₃,H₂. 모형 (가)△2♡2,(나)□2△2,(다)☆2□2. 기존 '이온 귀속 불가'는 당시 변환 상태 설명이며 원본은 온전하다.
- 선택8 p03 표: 모든 시작용액5mL,첨가A/B각5mL. 열 I/II/III; 첨가전 파란색/노란색/초록색; A첨가후 노란색/노란색/노란색; B첨가후 ㉠/노란색/파란색. ㄱ A산성,ㄴ㉠파란색,ㄷ첨가전I와A혼합하면중화열발생.
- 선택9 p03: 같은농도NaOH와HCl. NaOH V₁mL에HCl V₂mL→I;I에HCl V₂mL→II중성;II에HCl V₂mL→III. ㄱV₁=2V₂;ㄴI의Na⁺수/Cl⁻수=2;ㄷIII최다이온Na⁺. 과거 V₃/V₄는 원문 기호가 아니다.
- 선택10 p04: 도표는 수위가 아닌 좌표그래프. x축NaOH부피mL,y축HCl부피mL. (가)(5,10),(나)(10,30),(다)(20,20). (나)이온종류2가지. ㄴ염산의단위부피당음이온수가NaOH보다적다.
- 선택11 p04: ㉠㉡은Na⁺,H⁺,Cl⁻,OH⁻중하나; (나)Cl⁻수/H⁺수=4. 표 HCl/NaOH/㉠수÷㉡수: (가)10/10/2,(나)20/10/빈칸,(다)25/x/5. ㄱx=20;ㄴ(가)산성;ㄷ염산의단위부피당전체이온수가NaOH보다크다.
- 선택12 p04: HX→H⁺+X⁻,YOH→Y⁺+OH⁻,ZOH→Z⁺+OH⁻. HX10mL+YOH10mL→I, I+ZOH10mL→II. I의모든이온수비1:2:3;II의양이온종류2;단위부피당전체이온수YOH>ZOH. X⁻,Y⁺,Z⁺반응안함. ㄱII의X⁻:Y⁺=2:1;ㄴ(가)/(나)생성물분자수=2;ㄷHX10mL+ZOH20mL혼합액산성.
- 선택13 p04: ㉠은 개체군A/B 상호관계,㉡은 비생물→생물,㉢은 생물→비생물. 표(가)식물광합성으로대기산소농도증가;(나)연꽃줄기·뿌리구멍으로물에뜸;(다)?;ㄱ(가)=㉡;ㄴ물은연꽃에영향;ㄷ같은종개미분업이(다)예.
- 선택17 p05: 왼쪽레밍축0.1/1/10,오른쪽쇠족제비축0.001/0.1/10으로 서로 다른 로그축. t₁은 선이 교차하는 부근이며 원문 ㄴ은 두종개체수같다는 진술.
- 선택18 p05: 점선은 직전상태,실선은 해당상태. I은생산자증가·1차감소·2차감소,II는생산자증가·1차감소·2차유지,III는생산자감소·1차증가·2차증가. ㄱ㉡=III;ㄴ2차에너지㉠>㉢;ㄷ생산자감소에따른1차감소는㉠→㉡보다㉡→㉢관련.
- 선택19 p06: ㄷ빙하속¹⁸O/¹⁶O가간빙기에낮아진다.
- 선택20 p06: A쿠로시오위치,B캘리포니아위치,C남적도위치,D페루위치,E남극순환해류위치. 실제화살표·지도는p06참조.
- 선택22 p06: 가로축A→D,태양복사입사곡선㉠은오른쪽으로증가,지구복사방출곡선㉡은완만. 왼쪽부족/오른쪽과잉. 풍향은A-B동풍,B-C서풍,C-D동풍.
- 선택24 p07: ㉠은2019년10월과2020년1월사이,㉡은2020년4월과7월사이. 기존 '㉠=10월' 설명과 달리 점선 실제위치는p07참조. 압력비는서태평양/동태평양.
- 단답1 p07: 두핵종모두²³⁵₉₂U.
- 단답3·4 p07 공유표: NaOH/HCl/전체이온수=(가)30mL/10mL/4N,(나)30mL/20mL/6N. 단답4 NaOH9mL+HCl x mL일때중성,x요구.
- 단답7 p08: 원본 예시는 「메테인, 수불화 탄소 등의 기체」. 기존 추가된 아산화질소는 이 원문에 없다.
- 단답8 p08: 실제보기카드는5개 「극/해들리/페렐/페루/인도네시아」. 기존7개·엘니뇨/라니냐 카드라는 묘사는 잘못이다. 순환빈칸은㉠,홍수지역빈칸㉡. 원문5개카드에 '워커'는 없으며 임의로 추가하지 않는다.

### 원천 수식 객체92개
'''
eq=json.loads((base/'equations.json').read_text(encoding='utf8'));assert len(eq)==92
ann+='\n'.join(f'- EQ{i:03}: `{e.strip()}`' for i,e in enumerate(eq,1))+'\n'
a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(before)
pages=[];dst=Path('corpus/_images')/u
for f in sorted(base.glob('p*.png')):
 t=dst/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==8
patch(str(unit/'meta.yml'),[('pages: 7','pages: 8'),('render_tool: "hwp5html+PyMuPDF"','render_tool: "HWP CreatePageImage + Pillow PNG 160dpi"'),('transcribed_at: 2026-08-27','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];before=p.read_bytes();patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t全32ID/8면/92수식\ttranscribed\ttranscript.md 261008보완; p01~08.png\t사용자 직접정제 우선지시; 기존본문 보존, 표·수식·카드 오독 보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(base/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,equations=92,score_total=100,scope='author-selfcheck',warnings=['hwp5proc xmllint unavailable; XML parsed and raw 92 EqEdit independently counted']),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-science-20242F_intake_audit.md').write_text('''# EX-science-20242F 원본 정합성 대조
메인 루프 = Codex/OMX gpt-6-astra; author-selfcheck PASS, 독립감사 아님.
사용자 직접 정제 우선지시 적용. source8면=표지1+본문7,기대선택1~24·단답1~8=32,관측32,누락/중복/추가없음,배점100. 이미지8면 직접대조;92수식은XML개수와원천레코드개수일치. source_check/science_20242F/refinement_evidence.json 참조.
전사 보완에는 유형·해설을 넣지 않았다. 기존 무력화 추정 대신 실제 표·축·카드·식 복원. 단답8의 보기목록 불일치는 원문 자체의 내용 문제로 분석시 분리하며 원문을 고치지 않는다.
도구경고: xmllint 미설치2건. XML파싱과원천92레코드대조로 대체 확인; 변환단계 zero-warning 주장하지 않음.
''',encoding='utf8')
print('32 IDs, 8 pages, 92 equations, 100 points; corpus original prefix preserved')
