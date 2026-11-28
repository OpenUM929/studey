---
actor: main-loop
task: 2425_refine
target: output/260914/260914_01_2425_refine_prd.md (PRD) · analysis/refine/260914_*_request.md 26건 (정제 요청)
status: in-progress
model_mode: astra-only
updated: 2026-09-14
---

# WIP — 24·25년 중간·기말 26유닛 1차 정제

## 진행 표

| no | 범위 | state | 산출물 | 비고 |
|----|------|-------|--------|------|
| 0 | 원천·코퍼스 실측 | done | PRD §1 (32파일 58189125 B, 26ID) | 폴더 단위 실측, 개별 HWP명은 EXTRACTION_LOG #40~65 참조 |
| 1 | 운영 PRD 작성 | done | output/260914/260914_01_2425_refine_prd.md | self-check §5 포함 |
| 2 | 정제 요청서 26건 발행 | done | analysis/refine/260914_*_request.md 26건 | type-extractor 정의 §A 필드 준수, 실측 검증 완료 |
| 3 | 사람 정제 대기 | in-progress | — | 완료 신호 「정제 완료 <ID>」 대기, HOLD — 정제 대기(사람) |
| 4 | 정합성 감사 S2 | done | analysis/refine/260914_<ID>_intake_audit.md 13건 | 전건 PASS(수정요청 2건 발행·1건 corrected 해소, 금번 6건 추가 PASS) |

승인: user 2026-09-14 수행해줘 (key 1/2) — S1 착수 가능. rev-arbiter ruling (key 2/2)은 S2 진입 전 필요.

검증 (260914): analysis/refine 26건 sha256(파일명열)=fed3829f1336937e · tools/check_assurance_contract.py 실행 — 11 FAIL 전부 기존 파일(260910 WIP·RESUME·ruler gate)이며 본 작업 산출물 FAIL 0건.

이미지화 (260914): 사용자 제공 IMG 압축 15건으로 해결. 20242M 6유닛 + 20252M 7유닛 = 13유닛 pNN ingest 완료(전부 PNG 유효 1518x2150, meta render_dpi 184·render_tool·pages 기록). EX-science-20242M은 기존분(1620x2294, dpi160) 유지, 제공분 7p와 개수 일치 확인. 주의: 2025_2학기_기말_1학년_IMG 폴더명은 기말이나 내용물은 2025-2 중간(20252M) — 폴더명 오기재로 판정, 20252M에 귀속. 정답지 IMG 2건(20242M 서답형 1p, 20252M 정답 2p)은 대상A라 corpus 미반입. 잔여: 20242F 6 + 20252F 6 = 12유닛 렌더 대기.

시스템 직접 렌더 시도 기록: Hancom COM SaveAs 전멸(정품 Office 2022 확인 + Visible=True 재시도 포함) — 증거 analysis/refine/260914_render_log.jsonl, diag 4종. ingest 증거: analysis/refine/260914_ingest_log.jsonl (13행).


S2 감사 완료 (260914): 13유닛 전건 PASS — 내역은 analysis/wip/type-extractor_260914_2425_audit.md 유닛표 참조.
- 기존 7건(정보·수학1·수학2·한국사24·과학25·사회25·한국사25) + 추가 6건(사회24·영어25·국어24·영어24·국어25·과학24) =13.
- 수정요청 2건(science-20252M §1 인덱스 6줄, social-20252M header 23→28) 요청서에 체크박스 append済, korean-20252M 60.4→60.0/25→40은 260831 corrected로 해소.
- 금번 추가 6건: 신규 수정요청 0건, 누출 0건, BLOCKED 0건.

NEXT: 20242F·20252F IMG 12유닛분 제공 대기. 13유닛 완료분은 S2 감사 착수 가능 (arbiter 판정 선행).
