from pathlib import Path
import re,json,sys,shutil,hashlib
sys.path.insert(0,'tools');from textpatch import patch,read
u='EX-history-20251F';unit=Path('corpus')/u;b=Path('output/261008/source_check/history_20251F');p=unit/'transcript.md';before=p.read_bytes();s=read(str(p))[0];ls=s.splitlines();assert '## 261008 원본대조' not in s
starts=[i for i,l in enumerate(ls,1) if l.startswith('다음 밑줄 친 내용에') or re.match(r'\d+\. ',l) or l.startswith('[ 단답형')];assert len(starts)==30
items=[]
for j,lo in enumerate(starts):
 n=j+1 if j<24 else j-23;id=('선택' if j<24 else '단답')+str(n);hi=starts[j+1]-1 if j<29 else next(i for i,l in enumerate(ls,1) if l.startswith('● 수고'));text='\n'.join(ls[lo-1:hi]);score=float(re.search(r'\[\s*(\d+(?:\.\d+)?)\s*점',text)[1]);page=(2 if n<=5 else 3 if n<=11 else 4 if n<=15 else 5 if n<=19 else 6 if n<=23 else 7) if j<24 else (7 if n<=2 else 8)
 items.append(dict(id=id,lines=[lo,hi],stem=ls[lo-1],score=score,page=f'p{page:02}.png'))
assert round(sum(r['score'] for r in items),6)==100
ann='''
## 261008 원본대조
사용자 미완료 직접정제 우선 지시 적용. 메인 루프 Codex/OMX gpt-6-astra가8면=표지1+본문7을 전수대조했다. 선택1의 번호만 기존변환문에서 빠졌고 원본1번으로 복원한다. 선택24+단답6=30,선택80+단답20=100점.
- 선택1 p02: 밑줄은 사료 끝 '평안도 관찰사가 화공(火攻) 전술을 써서 모두 무찔렀다.' 부분이다. 앞선 이양선교섭 전체를 같은 사건으로 묶지 않는다.
- 선택5 p02 대화: '이 사건의 책임자로 대원군이 국외로 압송되었다는데,소식 들었는가?' / '그래? 그럼 중전께서 이제 환궁하실 수 있겠군!'. 답2개 요구.
- 선택6 p03: 근대우편업무를 시작한 건물 사진과 (가)사건 이후폐쇄 설명. 기존텍스트 보존.
- 선택10 p03 연표: 흥선대원군하야→강화도조약→갑신정변→동학농민운동→대한제국→러일전쟁. 사이 구간을 순서대로 (가)~(마)로 표시한다. 연도는 그림에 직접 인쇄되어 있지 않다.
- 선택12와13 p04는 별개자료이다. 12는 개항장무역,13은 금광·철도이권과활빈당 선언서. 13의 배점3.5점은 별도 다음줄이다.
- 선택17 p05 사진의 표제는 (가)'독립신문',(나)'제국신문'이다. 한성순보나 대한매일신보로 대체하지 않는다.
- 선택19 p05 두 조약사료 사이 아래방향 화살표와 (가)시기빈칸. 선택18은4사료 순서배열로 별개다.
- 선택5·7·15는답2개. 선택12·17·20·21·23은 <보기> 합답. 선택16은 '체류하던 기간에 볼 수 있었던'이라는 구간전체표현을 유지한다.
- 단답1 p07 수(帥)자기사진과 광성보·미군·2007대여/2024반환 설명. 현재사실의 갱신이 아니라 원문시점 진술로 보존한다.
- 단답2 p07 조항 네 개의 머리번호는 원본도 모두 '1.'이다. 항목중복이 아닌 문서에 찍힌 형식을 보존한다.
- 단답4 p08 조항표의순서: 관세부과(주어짐),곡물수출금지1개월전통지(⑴),다른나라에준혜택일체균점(⑵). 각2점총4점이며 순서대로 용어를 쓴다.
- 단답배점3·4·3·4·3·3. 단답3은 발문뒤 별도줄에3점. 본문하단실제1~7면을 p02~08에대응하며,기존변환문하단1면반복은필드변환잔재다. 검정펜/정자체조건을유지한다.

| ID | 기존본문줄 | 원본페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | corpus/_images/{u}/{r['page']} | {r['score']:g} |" for r in items)
a='\n'.join(s.rstrip('\n').split('\n')[-3:]);assert s.count(a)==1;patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(before)
pages=[]
for f in sorted(b.glob('p[0-9][0-9].png')):
 t=Path('corpus/_images')/u/f.name;assert not t.exists();shutil.copy2(f,t);pages.append(dict(path=t.as_posix(),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==8
patch(str(unit/'meta.yml'),[('pages: 7','pages: 8 # 표지1+본문7 실측'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow PNG"'),('transcribed_at: 2026-09-02','transcribed_at: 2026-10-08')])
p=unit/'verify_log.tsv';before=p.read_bytes();s=read(str(p))[0];a=s.rstrip('\n').split('\n')[-1];patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t30ID/8면/100점\ttranscribed\ttranscript.md 261008원본대조; p01~08.png\t사용자 직접정제 지시; 기존본문보존·대화/연표/신문표제/번호 보완; Codex/OMX gpt-6-astra\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(b/'refinement_evidence.json').write_text(json.dumps(dict(items=items,pages=pages,score_total=100,scope='author-selfcheck'),ensure_ascii=False,indent=2),encoding='utf8')
Path('analysis/refine/261008_EX-history-20251F_intake_audit.md').write_text('# EX-history-20251F 정합성 대조\n메인 루프 Codex/OMX gpt-6-astra author-selfcheck PASS,독립감사 아님.\n선택24+단답6=30,80+20=100점,원본8면.6이미지와본문/페이지대조. 선택1밑줄/5대화/10연표/17신문사진표제/단답1수자기 확인. 선택13·단답3의 별도배점줄포함.12·13별개자료,복수3개/합답5개 구별. 유형정답 누출없이 사실보완,기존본문/원장prefix 보존.\n근거 output/261008/source_check/history_20251F/refinement_evidence.json.\n',encoding='utf8')
print('author intake PASS: 30 IDs, 100 points, 8 pages; independent audit not run')
