from pathlib import Path
import re,json,sys,shutil,hashlib
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-history-20241M';unit=Path('corpus')/u;b=Path('output/261008/source_check/history_20241M')
p=unit/'transcript.md';before=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본대조' not in s
starts=[i for i,l in enumerate(ls,1) if re.search(r'\[\s*(?:총\s*)?\d+(?:\.\d+)?\s*점\s*\]',l) and (l.startswith('다음') or l.startswith('‘㉠') or l.startswith('‘㉡') or l.startswith('[ 서술형'))]
assert len(starts)==29
items=[]
for j,lo in enumerate(starts):
 n=j+1 if j<25 else j-24;id=('선택' if j<25 else '서술')+str(n);hi=starts[j+1]-1 if j<28 else next(i for i,l in enumerate(ls,1) if l.startswith('● 수고'))
 score=float(re.search(r'\[\s*(?:총\s*)?(\d+(?:\.\d+)?)\s*점\s*\]',ls[lo-1])[1]);page=(2 if n<=5 else 3 if n<=12 else 4 if n<=16 else 5 if n<=21 else 6) if j<25 else 7
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],score=score,page=f'p{page:02}.png',shared_lines=[111,114] if 7<=n<=9 and j<25 else []))
assert round(sum(r['score'] for r in items),6)==100
ann='''
## 261008 원본대조
사용자 미완료 직접정제 지시에 따라 메인 루프 Codex/OMX gpt-6-astra가 원본을 대조했다. 기존 전사·기존 기록은 보존한다. 실물 7면=표지1+본문6. 본문 하단은 [6-1]~[6-6]이며 기존 변환문 반복 [6-4]는 필드 변환 잔재다.
선택형은 원본 1~25번을 순서대로 복원한다. 선택23은 두 개 선택, 선택2·14·25는 <보기> 합답. 선택7~9는 공통 자료를 사용한다. 원본 선택22 발문은 '행정 구역'이며 기존 전사 '구열'을 정정한다.

### 그림·번호 정보 보완 (판단 없이 원본 사실 기록)
- 선택2 p02: 체험 프로그램 설명에 계급 분화, 반달 돌칼, 환호·목책, 반달 돌칼 미니어처 만들기가 제시되어 있다. (가)는 시대 빈칸이다. 원문 그림과 <보기>는 p02에서 함께 읽는다.
- 선택4 p02: 북부 지도와 교사 질문을 결합한다. 질문은 마가·우가·저가·구가라는 가축 이름을 붙인 지배자들을 단서로 제시한다.
- 선택6 p03: 흙으로 불규칙하게 쌓은 성 사진과 '첫 번째 수도', '(가) 국가'의 설명 자료다.
- 선택7~9 p03: ㉠ 왕이 군대3만으로 한성을 함락하고 왕을 죽임 / ㉡ 왕이 관산성에서 신라군과 싸우다 죽음. 세 문항의 공통 자료는 기존본문 L111~114다.
- 선택12 p03: 연표 경계는 나·제 동맹 결렬→살수 대첩→나·당 연합→사비성 함락→매소성 전투→기벌포 전투. 사이 구간을 순서대로 (가)~(마)로 표시한다.
- 선택14 p04: 석굴암 사진을 포함한 SNS 형식. 사각형 전실과 원형 주실 구조, 서라벌·불교 관련 설명 및 국가 빈칸(가)이 있다.
- 선택15 p04: 가야 지도에서 A는 낙동강 상류 고령 부근, B는 하류 김해 부근에 표시된다. A/B 순서를 임의 교체하지 않는다.
- 선택20 p05: '과거 합격자의 승진 비율'. 총821명, 2품이상47.3%(388명),3~5품24.8%(204명),6~9품15.8%(130명),기타12.1%(99명). 출처 표기는 『고려 시대 음서제와 과거제 연구』,1990. 단순 제도 명칭 표가 아니라 품계별 분포 그림이다.
- 선택22 p06: (가)는 북쪽 서경을 포함한 북계 영역, (나)는 남서쪽 전라도 영역에 표시된다. 동계·서해도·개경/교주도·양광도·경상도·탐라 등 지명이 함께 보인다.
- 선택23 p06: 향로 사진, 윗부분 봉황과 그 아래 삼신산이라는 본문 설명. '두 개' 요구를 보존한다.
- 선택24 p06: ①돌로 된 짐승상 ②동물 벽화 ③석탑 ④문자가 새겨진 비석 ⑤두 부처가 나란히 앉은 상 사진. 이미지 자체에 국가명은 없다. 정답 추론을 전사에 넣지 않는다.
- 서술1 p07: 승탑 사진, 교종과 '이 종파' 대비. 명칭2점+내용3점.
- 서술2 p07: 글자들이 연결된 법계도 도판. 본문 '○○일승법계도', 명칭2점+내용3점.
- 서술3 p07: (가)에서 혜공왕까지 약126년, (가)와 직계후손 왕위계승. (나) 기준의 (다), 이전·이후 시기 빈칸까지 총5개 명칭, 각2점.
- 서술4 p07: 왕 아래 (가),(나) 두 기구, (가) 밑에 '(국방)'. 중서문하성 아래 (다)와 낭사, 상서성 아래 이부·병부·호부·형부·예부·공부, 중추원 아래 (라)와 승선, 별도 어사대·삼사. 낭사와 어사대를 대간으로 연결한다. ⑴가~라 명칭각3점+가·나 운영방식4점=16점, ⑵나의 주업무4점, 합20점. 구조의 수직·수평 연결은 p07 원본을 근거로 한다.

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
p=unit/'verify_log.tsv';before=p.read_bytes();s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t29ID/7면/100점\ttranscribed\ttranscript.md 261008원본대조; p01~07.png\t사용자 직접정제 지시; 번호·공통자료·도표·조직도 보완; 기존본문보존; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-history-20241M_intake_audit.md').write_text('# EX-history-20241M 정합성 대조\n메인 루프 Codex/OMX gpt-6-astra, author-selfcheck PASS. 독립감사 아님. 사용자 직접정제 우선 지시 적용.\n선택25+서술4=29,60+40=100점,물리7면=표지1+본문6. 본문 전수페이지 대조,22이미지 참조 유지. 원본 선택번호 복원·7~9공통자료·20승진분포·24사진선지·서술4조직도와 배점분할 보완. 기존본문/원장prefix 보존. 정답/유형 누출 없는 사실 보완이다.\n근거 output/261008/source_check/history_20241M/refinement_evidence.json 및 p01~07.\n',encoding='utf8')
print('author intake PASS: 29 IDs, 100 points, 7 pages; independent audit not run')
