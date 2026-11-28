[정제 요청] 261013 --- EX-korean-20261F

1. 코퍼스ID: EX-korean-20261F (DATA_STANDARD §1.3 정규식 통과형) · 자료 등급: 1 (기출) · 회차: 2026-1F · 과목: korean (국어)

2. 원본: origin_data/EX-korean-20261F/ 내 1학년1학기_중간_공통국어1_1.pdf · 1학년1학기_중간_공통국어1_2.pdf (12쪽 합계 — PyMuPDF 실측, 텍스트 레이어 0, 전 페이지 스캔본). 표지(p01)의 인쇄 선언 문항 수·총점·쪽수: 렌더 이미지로 실측, 못 재면 ⚠️미확인.
      특기: 공통국어1과 (1학기 기말 — 표지 인쇄 확인, 파일명의 '중간' 표기와 충돌, 표지 선언 채택). 두 파일은 같은 시험의 제1부(p01~p06)/제2부(p07~p12) 스캔

3. 산출물 4종 (전사 담당 작성, 시스템은 작성 금지 — 단 261013 사용자가 이번 범위에 직접 정제를 명시 승인):
   - corpus/_images/EX-korean-20261F/pNN.png -- 전 12쪽 렌더 **완료** (PyMuPDF dpi=160, 261013, `임시 스크립트(Temp/opencode/setup_intake.py + fix_and_render.py)` — 지침 §1단계)
   - corpus/EX-korean-20261F/transcript.md -- 이미지 기반 축자 전사, 도표 문항은 이미지 링크 필수(§2-b), 계수·좌표 byte-equal
   - corpus/EX-korean-20261F/verify_log.tsv -- transcribe/unreadable 행 (DATA_STANDARD §5.7-A)
   - corpus/EX-korean-20261F/meta.yml -- transcribed_at/render_dpi/render_tool/confidence/pages/items 전부 채움
   규격: corpus/_README.md 1차 정제 게이트·§2-a P-지문·§2-b 유형 우선 판독, DATA_STANDARD §5.7·§5.7-A.

4. 금지: 유형ID·변형축·함정·Tier 기재 금지. 값 추측 금지 — 판독 불가는 verify_log unreadable 행으로 남기고 유닛은 진행(개별 수치 1칸 불량으로 유닛 중단 금지). 인용 산문 지문은 §2-a -- 전문 전사 금지, 이미지 링크 + 구조 사실(단락 수·대략 어휘 수·첫 5어/마지막 5어·빈칸 위치와 형태) + 지시문 원문만.

5. 유형 정보는 정확히 (원칙 13-a, §2-b): 발문 요구 행동 · 수식·식 구조와 표기 관행 · <조건>/<보기> 박스 · 선택지 구조(5지선다/ㄱㄴㄷ 합답형) · 문항 간 자료 공유 · 배점대 · 단원 귀속 단서 · 함정 후보 문면 · 도표·그림·표 링크. 확대·재렌더로 반드시 복원, 복원 실패 시 그 문항 BLOCKED. 개별 수치는 원문 그대로 관측만 (값 진위 판단 금지 — 인쇄 오탈·누락 의심은 관측 행으로만).

6. 기록: verify_log actor = refiner-human / refiner-ai (AI 모델명은 reason에). meta.yml method에 도구·AI 모델명 기록.

7. 완료 신호: 전사 담당이 [정제 완료 EX-korean-20261F]를 알리면 정합성 감사(S2, type-extractor)를 시작한다.

---
상태 (261014): ID 정정 EX-korean-20261M→EX-korean-20261F (표지 '기말고사' 인쇄 확인). origin_data 수령 + 전 페이지 렌더 완료. vision 판독 대기 — 지정 모델(gpt-6-astra) 계정 잔액 부족으로 HOLD — resource exhausted (MODEL_MODE_POLICY §2(c)). 대체 모델·도구 사용은 사용자 승인 필요.
