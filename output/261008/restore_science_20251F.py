from pathlib import Path
import json,re,sys,shutil,hashlib
sys.path.insert(0,'tools');from textpatch import patch
u='EX-science-20251F';unit=Path('corpus')/u;out=Path('output/261008/source_check/science_20251F')
p=unit/'transcript.md';old=p.read_bytes();s=p.read_text(encoding='utf-8');ls=s.splitlines();end=ls.index('```')+1
prefixes=('그림','다음은','표는','원자와','이중가닥','(가)와','[ 단답형')
starts=[(i,l) for i,l in enumerate(ls,1) if i<end and l.startswith(prefixes)];assert len(starts)==29
items=[]
for j,(lo,stem) in enumerate(starts):
    hi=starts[j+1][0]-1 if j+1<len(starts) else end-1
    score=sum(map(float,re.findall(r'\[\s*(\d+(?:\.\d+)?)\s*점','\n'.join(ls[lo-1:hi]))))
    page=2 if j<5 else 3 if j<9 else 4 if j<13 else 5 if j<17 else 6 if j<20 else 7 if j<24 else 8
    items.append(dict(id='선택'+str(j+1) if j<24 else '단답'+str(j-23),lines=[lo,hi],stem=stem,page=f'p{page:02}.png',score=round(score,1)))
assert round(sum(i['score'] for i in items),5)==100
eq=json.loads((out/'equations.json').read_text(encoding='utf-8'));assert len(eq)==25
ann='''
## 3. 261008 원본대조 보완
사용자 미완료 정제 직접 수행 승인 적용. 메인 루프(Codex/OMX gpt-6-astra)가 HWP 원본8면(표지1+본문7)을 직접 대조했다. 기존본문은 보존한다. 자동번호 소실 및 수식25객체를 아래에 보완한다. 모든 도표는 corpus/_images/EX-science-20251F/p01.png~p08.png(160dpi)를 함께 읽는다.

| 원본 ID | 기존본문 줄 | 물리페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | {r['page']} | {r['score']:g} |" for r in items)+'\n'
ann+='''
### 누락 수식·그림내 텍스트 보완 (정답·유형 아님)
- 선택2 p02: 상수 수치는 1.380649×10⁻²³ J/K. 학생B는 「㉡은 플랑크 상수(h)야」라고 말한다.
- 선택3 p02: U는 전기에너지,V는전압,Q는전하량. 원본 제시식 U=VQ. 원본은 1/2를 표기하지 않았으므로 그대로 보존한다. 선지③은 kg·m²/(s³·A) 의도이나 원본 인라인 표기는 kg·m²/s³·A다. 분모 괄호를 원문에 있었던 것처럼 인용하지 않는다.
- 선택10 p04: 전기전도도=길이(m)/[단면적(m²)×저항(Ω)]. A=6.0×10⁷,B=2.2,C=2.2,D=㉠. ㄱ:㉠은6.0×10⁷보다크다. B와C는 원본에 같은2.2가 인쇄되어 있다.
- 선택18 p06: ㄴ 농도차는 t₁일 때가 t₂일 때보다크다; ㄷ 모세혈관에서 폐포로 CO₂이동. 그래프 가로축시간,t₁<t₂,세로축㉠의세포안농도,평형농도C.
- 선택19 p06: 표의 비 ㉠/㉡은 I=2/3,II=0,III=1. ㄷ의 비는 (세포 안으로 들어오는 물의 양)/(세포 밖으로 빠져나가는 물의 양).
- 선택20 p06: 기포정지 후 t₂에 Y추가. ㄷ 효소기질복합체양은 t₁일 때가 t₃일 때보다 많다.
- 선택21 p07: ㄴ 효소없을때 활성화에너지는 E₂이다; ㄷ X농도증가하면 E₁감소. 그래프 E₁은 반응물-생성물 높이차,E₂는 두봉우리차,E₃는 낮은봉우리-반응물 높이차.
- 선택22 p07: ㄴ 가닥II의 ㉠/㉢은 RNA Y의 ㉡/G와같다. 표 T,㉠,G,㉡,㉢,합계; I은G10·합계100,II는㉠30·합계100,RNA는㉢25·합계100.
- 선택23 p07 그림속 발언: 학생A 「DNA에서 1개의 3염기조합은 3개의 아미노산에 대한 정보를 저장합니다.」 학생B 「멜라닌 합성 효소 유전자에는 멜라닌 색소에 대한 유전 정보가 저장되어 있습니다.」 학생C 「RNA의 코돈 서열에 따라 단백질을 구성하는 아미노산의 서열이 결정됩니다.」
- 선택24 p07: DNA9자리 순서 [㉢,㉣,㉠,㉠,?,?,?, ?,㉡], RNA9자리 순서 [?,?,?,?,?,㉣,?,㉠,?]. 단백질 ⓐ-X-ⓔ. 기존 변환표는 빈칸 자리를 소실했으므로 이9자리 대응과 원본을 기준으로 한다. RNA왼쪽부터 번역하며 개시/종결을 고려하지 않는 조건 보존.
- 단답1 p08:1AU=1.5×10⁸km,1pc=3.0×10¹³km,1yr=365.25d,보이저1호속력3.5AU/yr. 요구단위pc/Myr를 답에 써야 한다.
- 단답2 p08: 그림 화살표 순서 「㉠ 광물」→「규소로 만든 ㉡」→「반도체 소자」. 배점은 합계5.0점/각2.5점이다. 각2.5를 합계에 더하지 않는다.
- 단답5 p08: DNA윗가닥 ATGGCGCGAGTCTCA,아랫가닥 TACCGCGCTCAGAGT; RNA UACCGCGCUCAGAGU. 단백질 ⓐ-(가)-ⓑ. 코돈표 UAC,UAU→ⓐ;AGU,AGC→ⓑ;GCU,GCG→ⓒ;CAG,CAA→ⓓ;CGC,AGA→ⓔ. 부분점수없음.

### 원천 EQEDIT 객체25개 (제어어는 교과 표기 아님)
'''
ann+='\n'.join(f'- EQ{i:03}: `{e}`' for i,e in enumerate(eq,1))
a=ls[-2]+'\n```';assert s.count(a)==1;patch(str(p),[(a,a+'\n'+ann)]);assert p.read_bytes().startswith(old)
pages=[];dst=Path('corpus/_images')/u
for f in sorted(out.glob('p*.png')):
    t=dst/f.name
    if t.exists():assert t.read_bytes()==f.read_bytes()
    else:shutil.copy2(f,t)
    pages.append(dict(path=str(t).replace('\\','/'),sha256=hashlib.sha256(t.read_bytes()).hexdigest()))
assert len(pages)==8
p=unit/'meta.yml';patch(str(p),[('pages: 7','pages: 8'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "HWP CreatePageImage + Pillow lossless PNG"'),('transcribed_at: 2026-09-02','transcribed_at: 2026-10-08'),('method: "hwp2md.py(hwp5html) 변환 텍스트 축자 보존 + build_corpus_unit.py 수율 대조"','method: "기존본문 보존 + HWP8면 시각대조 + 25수식 및 도표위치 보완; Codex/OMX gpt-6-astra, 사용자 정제 승인"')])
p=unit/'verify_log.tsv';s=p.read_text(encoding='utf-8');a=s.rstrip().split('\n')[-1];before=p.read_bytes();patch(str(p),[(a,a+'\n2026-10-08\ttranscribe\t전체29문항/8면/25수식객체\ttranscribed\ttranscript.md §3; p01.png~p08.png\t사용자 미완료 직접 정제 승인. Codex/OMX gpt-6-astra 직접대조; 기존본문 보존, 수식·빈칸배치 보완.\thigh\tmain-loop')]);assert p.read_bytes().startswith(before)
(out/'refinement_evidence.json').write_text(json.dumps(dict(scope='author-selfcheck',items=items,pages=pages,equations=25,score_total=100,warnings=[]),ensure_ascii=False,indent=2),encoding='utf-8')
Path('analysis/refine/261008_EX-science-20251F_intake_audit.md').write_text('''# EX-science-20251F 정합성 대조 — 261008
메인 루프(Codex/OMX gpt-6-astra), author-selfcheck PASS. 독립감사 아님.
선택24+단답5=29문항,배점100,물리8면(표지1+본문7),원천수식25. 기존변환의 번호·수식·선택24 빈칸위치·그림내 발언을 원본으로 보완. 단답2 각2.5점은 합계5점 안의 부분배점이다.
근거: output/261008/source_check/science_20251F/refinement_evidence.json. 원문내용을 임의 정정하지 않으며 U=VQ와 동일전도도2.2 인쇄를 보존했다. 질문의 내용타당성은 분류보고서에서 분리한다.
''',encoding='utf-8')
print('RESTORED29 IDs/8pages/25equations/100points; original prefixes preserved')
