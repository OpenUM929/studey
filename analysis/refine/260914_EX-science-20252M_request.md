[정제 요청] 260914 -- EX-science-20252M

1. 코퍼스ID: EX-science-20252M (DATA_STANDARD 1.3 정규식 통과형) · 자료 등급: 1 (기출, 학교 출제 원안) · 회차: 2025-2M · 과목: science (통합과학2-병합)

2. 원본: origin_data/2025_2학기_1학년_중간/ 내 해당 과목 고사원안 HWP 1건 (과학 20242M만 PDF 원안 1건) -- 개별 파일명은 한글명이라 EXTRACTION_LOG #40~65에서 확인. 페이지 수·표지 선언 문항 수·총점: 사람이 PDF화본과 표지에서 실측, 측정 불가면 미확인으로 기록.
   소속 회차 공용 정답지(A7~A12)는 대상A라 코퍼스ID 미발급 -- meta answer_key 추적만 한다.

3. 산출물 4종 (사람이 작성, 시스템은 작성 금지):
   - corpus/_images/EX-science-20252M/pNN.png -- PDF화본 전 페이지, PyMuPDF dpi 160 권장(dpi>=130 필수), 페이지 수 = PDF화본 페이지 수.
   - corpus/EX-science-20252M/transcript.md -- 이미지 기반 축자 전사, 도표 문항은 이미지 링크 필수, 계수·좌표 byte-equal.
   - corpus/EX-science-20252M/verify_log.tsv -- transcribe/unreadable 행 (DATA_STANDARD 5.7-A).
   - corpus/EX-science-20252M/meta.yml -- transcribed_at/render_dpi/render_tool/confidence/pages/items 전부 채움.
   규격: corpus/_README.md 게이트·2-a P-지문·2-b 유형우선, DATA_STANDARD 5.7·5.7-A, DOC_LOCATION 3-1.
   사용 가능 도구: tools/build_corpus_unit.py · tools/hwp2md.py · tools/render_hwp_pages.py (HWP는 origin_data에 PDF화본 병치, 원본 훼손 금지).

4. 금지: 유형ID·변형축·함정·Tier 기재 금지. 값 추측 금지 -- 판독 불가는 verify_log unreadable 행으로 남기고 유닛은 진행(개별 수치 1칸 불량으로 유닛 중단 금지). 인용 산문 지문(영어 장문 등)은 P-지문 예외 -- 전문 전사 금지, 이미지 링크 + 단락 수·대략 어휘 수·첫 5어/마지막 5어·빈칸 위치와 형태·지시문 원문만.

5. 유형 정보는 정확히 (원칙 13-a, 2-b): 발문 요구 행동 · 수식·식 구조와 표기 · 조건 박스 · 선택지 구조(5지선다/합답형) · 문항 간 자료 공유 · 배점대 · 단원 귀속 단서 · 함정 후보 문면 · 도표 링크(HWP imgrefs 해소). 확대·재렌더로 반드시 복원, 복원 실패 시 그 문항 BLOCKED. 개별 수치는 원문 그대로 관측만 적는다.

6. 기록: verify_log actor = refiner-human / refiner-ai (AI 모델명은 reason에). meta.yml method에 도구·AI 모델명 기록.

7. 완료 신호: 사람이 [정제 완료 EX-science-20252M]를 알리면 정합성 감사(S2)를 시작한다. 그 전까지 시스템은 대기한다.

PRD: output/260914/260914_01_2425_refine_prd.md (model_mode: astra-only).

## 수정요청 260914 (S2 감사 확정 결함)

- [ ] transcript §1 인덱스 39~44행: 서술형 배점 6줄(3/3/4/7/3/2)을 본문 인쇄값(서술형1 10 · 서술형2 10 · 서술형3 2 · 서술형4 2 · 서술형5 6 · 서술형6 10)으로 정정할 것. 근거: p08 지면. 상세: analysis/refine/260914_EX-science-20252M_intake_audit.md
