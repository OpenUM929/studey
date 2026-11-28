from pathlib import Path
import sys,re,json,shutil,hashlib
sys.path.insert(0,'tools')
from textpatch import patch
u='EX-science-20251M';unit=Path('corpus')/u;scratch=Path('output/261008/source_check/science_20251M')
p=unit/'transcript.md';before=p.read_bytes();s=p.read_text(encoding='utf-8');lines=s.splitlines()
starts=[(i,l) for i,l in enumerate(lines,1) if l.startswith(('그림','다음은','표는','지표면','A~D','[ 서술형'))]
assert len(starts)==32
end=next(i for i,l in enumerate(lines,1) if l=='```')
rows=[]
for j,(lo,l) in enumerate(starts):
    key='선택'+str(j+1) if j<24 else '서술'+str(j-23)
    hi=starts[j+1][0]-1 if j+1<len(starts) else end-1
    page=(2 if j<4 else 3 if j<8 else 4 if j<12 else 5 if j<16 else 6 if j<20 else 7 if j<22 else 8 if j<26 else 9 if j<30 else 10)
    scores=re.findall(r'\[\s*(\d+(?:\.\d+)?)\s*점\s*\]', '\n'.join(lines[lo-1:hi]))
    rows.append(dict(id=key,lines=[lo,hi],page=f'p{page:02}.png',score=round(sum(map(float,scores)),1),stem=l))
assert round(sum(r['score'] for r in rows),5)==100
equations=json.loads((scratch/'equations.json').read_text(encoding='utf-8'));assert len(equations)==107
ann='''
## 3. 261008 원본 페이지·문항번호·수식 보완

사용자 미완료 정제 직접 수행 지시에 따라 메인 루프(Codex/OMX gpt-6-astra)가 원본 PDF10면을 직접 대조했다. 물리10면=표지1+본문9. 이전 변환에서 자동 문항번호와 수식107객체가 빠졌다. 이전 본문은 보존하고 아래 문항번호·원문 줄 대응 및 누락 기호를 함께 읽는다. 정답·유형 판단은 넣지 않는다.
원본 PDF: origin_data/2025_1학기_1학년_중간/2025_1학기_중간_1학년_통합과학1_고사원안.pdf
페이지 파일은 corpus/_images/EX-science-20251M/ 아래 p01.png~p10.png(160dpi)이다. p01은 표지.

| 원본 ID | 기존 본문 줄 | 페이지 | 배점 |
|---|---|---|---|
'''
ann+='\n'.join(f"| {r['id']} | L{r['lines'][0]}–{r['lines'][1]} | {r['page']} | {r['score']:g} |" for r in rows)+'\n'
ann+='''
### 원본에 따른 누락 기호·표 구조 보완
- 선택7(p03): W~Z. 빗금 위치 (1주기1족),(2주기16족),(3주기13족),(3주기17족). W의 양성자수8, Y는 고체 전도성·전성, Z는 연료전지 연료. 보기 ㄱ Z는 알칼리금속; ㄴ ZX는 수용액 전도성; ㄷ 액체상태 전도성 Z₂W > Y₂W₃.
- 선택8(p03): 분자 XYZ, 주기 X<Y<Z. ㄱ XYZ에서 Z는 Ar과 같은 전자배치; ㄴ Y₂에 다중결합; ㄷ 원자가전자수 X와 Z가 같다.
- 선택9(p04): A~C는 Li,Na,K 중 하나; 녹는점 A<B<C. 실험 A~C. 보기 ㄱ 반응성 A<B<C; ㄷ A~C는 전자를 얻어 음이온이 된다.
- 선택10(p04): 할로젠 X; X₂ 담황색 기체; 반응식 X₂+H₂→2HX. ㄱ HX수용액 산성; ㄴ HX에서 X는 He과 같은 전자배치; ㄷ 공유전자쌍수 X₂와 HX가 같다.
- 선택11(p04): 분자 ABC, 원자번호 A<B<C. 요구 분수는 (B₂의 공유 전자쌍 수)/(AC₄의 공유 전자쌍 수). 선지 순서 1/5,1/4,2/5,1/2,3/4.
- 선택12(p04): 원자 X,Y,Z. 원자가전자수 a,2,5; 주기2,b,c; (원자번호)/(전자가 들어 있는 전자껍질 수) 각각4,4,5. 요구 a/(b×c). 선지1/3,2/3,1,3/2,2. HWP수식 스크립트의 닫는 괄호 누락은 이 PDF 분수 배치로 확인했다.
- 선택13(p05): 보기 ㄷ의 비는 (O 원자 수)/(Si 원자 수).
- 선택18(p06): 힘 F, 그래프 최대 연직운동량 p, 중력가속도10m/s². ㄴ F의 크기20N; ㄷ p는8kg·m/s. F는 P~Q 구간에서만 작용하며 B곡선은0.2초에서4로 올라간 뒤 일정하다.
- 선택21(p07): 초기높이 h,2h,2h; C는 반발 후 h에서 속력0.
- 선택22(p07): 질량 A=3kg,B=5kg; 충돌시간 t,2t. 면적은 B가 A의1.25배.
- 서술3(p09): 화합물 A₂B; a,b는3이하 자연수; 이온은 Aᵃ⁺,Bᵇ⁻,Aᵃ⁺. 1) B의 원자가전자수를 근거로 B₂의 공유전자쌍수; 2) A의 원자가전자수를 근거로 A와 Cl의 화학식.
- 서술7(p10): 높이 H_A,H_B; 충돌시 연직속력 V_A,V_B와 요구 V_A:V_B. 2초 지연 출발, B의 수평속력10m/s, 수평거리30m.
- 서술8(p10): 초기 운동량 크기 p; t=0에서 P, t=t₀에서 Q와 충돌; 접촉시간0.5t₀; t=4t₀에 다시 P. 평균힘을 p,t₀만으로 서술. 새로운 기호를 도입하면 설명해야 한다는 조건을 보존한다.

### 수식 객체 원문 순서 (HWP EQEDIT)
아래는 원천 객체 추출값이다. 가독성·분수 구조는 위 보완문과 페이지가 기준이며 스크립트 제어어를 교과 기호로 오인하지 않는다.
'''
ann+='\n'.join(f'- EQ{i:03}: `{e}`' for i,e in enumerate(equations,1))+'\n'
anchor=lines[-2]+'\n```';assert s.count(anchor)==1
patch(str(p),[(anchor,anchor+'\n'+ann)]);assert p.read_bytes().startswith(before)
dst=Path('corpus/_images')/u
page_records=[]
for f in sorted(scratch.glob('p*.png')):
    target=dst/f.name
    if target.exists():assert target.read_bytes()==f.read_bytes()
    else:shutil.copy2(f,target)
    page_records.append(dict(path=str(target),sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
assert len(page_records)==10
p=unit/'meta.yml';patch(str(p),[('pages: 9','pages: 10'),('render_dpi: null','render_dpi: 160'),('render_tool: "hwp2md.py"','render_tool: "PyMuPDF source PDF 160dpi"'),('transcribed_at: 2026-09-02','transcribed_at: 2026-10-08'),('method: "hwp2md.py(hwp5html) 변환 텍스트 축자 보존 + build_corpus_unit.py 수율 대조"','method: "기존본문 보존 + PDF10면 직접대조 + HWP EQEDIT107개 및 문항번호 보완; Codex/OMX gpt-6-astra, 사용자 정제 승인"')])
p=unit/'verify_log.tsv';s=p.read_text(encoding='utf-8');old=p.read_bytes();a=s.rstrip().split('\n')[-1]
row='2026-10-08\ttranscribe\t전체32문항/10면/107수식객체\ttranscribed\ttranscript.md §3; p01.png~p10.png\t사용자 미완료 직접 정제 승인. Codex/OMX gpt-6-astra PDF 전면 직접 대조, 기존원문 보존.\thigh\tmain-loop'
patch(str(p),[(a,a+'\n'+row)]);assert p.read_bytes().startswith(old)
evidence=dict(scope='author-selfcheck',items=rows,pages=page_records,equations=107,score_total=100,warnings=['hwp5proc xmllint absent; XML parsed and 107 EqEdit matched; native PDF controls interpretation'])
(scratch/'refinement_evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding='utf-8')
Path('analysis/refine/261008_EX-science-20251M_intake_audit.md').write_text('''# EX-science-20251M 정합성 대조 — 261008
작성자 메인 루프, Codex/OMX = gpt-6-astra. author-selfcheck PASS, 독립감사 아님.
원본 PDF10면 모두 직접 확인. 표지 선택24+서술8=32, 실제32ID, 배점33표식100점. HWP 자동번호와107수식 소실을 원문보존 append로 보완했다. 식별자·원문줄·페이지·점수·이미지SHA256은 output/261008/source_check/science_20251M/refinement_evidence.json.
도구 경고: hwp5proc에서 xmllint 미설치 경고가 발생했으나 XML 파싱 및 EqEdit107=원천레코드107 확인. 분수는 원본 PDF로 직접 대조. 도구 경고를 숨기거나 무경고 렌더링 실패로 간주하지 않는다.
전사물에는 유형/풀이/정답을 넣지 않았다. 원문 PDF가 영상전용(텍스트0)이므로 자동 OCR 결과를 완전성 근거로 삼지 않는다.
''',encoding='utf-8')
print('RESTORED:32 IDs,10 pages,107 equations,100 points; old transcript/ledger prefix preserved')
