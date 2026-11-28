---
actor: type-extractor (main-loop direct, astra-only)
task: 2425_audit
target: analysis/refine/260914_<ID>_intake_audit.md 13건 (S2 정합성 감사)
status: done
model_mode: astra-only
instruction: .claude/agents/type-extractor.md (B audit, verdicts PASS/PASS(BLOCKED n)/RETURN)
updated: 2026-09-14
---

# WIP — S2 intake audit 13유닛 (제공 IMG) — DONE

## 전제 (실측)

- A축 원본 페이지 수: HWP에 페이지 개념 없음 + PDF화본 부재 → 제공 PNG 세트를 렌더 산출물로 간주, 표지 선언 총쪽수와 대조는 B축에서 수행. PDF화본 미비는 S1 step 0 잔여로 감사서에 기록 (A 통과/차단이 아니라 관측).
- C축: 전 문항 이미지 대조. D축: grep 명령+출력 증거.

## 유닛표 — 전건 PASS (N=M=items, BLOCKED 0, 누출 0)

| ID | pNN | pages(meta) | items | verdict | audit file | 비고 |
|----|-----|-------------|-------|---------|------------|------|
| EX-info-20252M | 4 | 4 | 25 | PASS | 260914_EX-info-20252M_intake_audit.md | — |
| EX-math1-20242M | 7 | 7 | 22 | PASS | 260914_EX-math1-20242M_intake_audit.md | — |
| EX-math2-20252M | 7 | 7 | 22 | PASS | 260914_EX-math2-20252M_intake_audit.md | — |
| EX-history-20242M | 8 | 8 | 28 | PASS | 260914_EX-history-20242M_intake_audit.md | — |
| EX-science-20252M | 8 | 8 | 29 | PASS+수정요청1 | 260914_EX-science-20252M_intake_audit.md | transcript §1 인덱스 서술형 배점 6줄(3/3/4/7/3/2→10/10/2/2/6/10) — 요청서 체크박스 발행됨 |
| EX-social-20252M | 8 | 8 | 25 | PASS+수정요청1 | 260914_EX-social-20252M_intake_audit.md | header 23→28건 불일치 인덱스 정정 — 요청서 체크박스 발행됨 |
| EX-history-20252M | 8 | 8 | 29 | PASS | 260914_EX-history-20252M_intake_audit.md | — |
| EX-social-20242M | 9 | 9 | 28 | PASS | 260914_EX-social-20242M_intake_audit.md | 2026-09-14 추가 감사, 관측 1건(§5 98.7점 문장→100점 정본, 인덱스 문장 오류이나 차단 아님) |
| EX-english-20252M | 12 | 12 | 32 | PASS | 260914_EX-english-20252M_intake_audit.md | 2026-09-14 추가 감사, 선택 27+서답 5=32, 70+30=100 |
| EX-korean-20242M | 13 | 13 | 28 | PASS | 260914_EX-korean-20242M_intake_audit.md | confidence medium(조판 평탄화) — 차단 아님, 운율 재분석 시 원본 HWP 대조 필요 |
| EX-english-20242M | 13 | 13 | 30 | PASS | 260914_EX-english-20242M_intake_audit.md | 선택 24+서답 6=30, 70+30=100, bindata 6/6 |
| EX-korean-20252M | 16 | 16 | 32 | PASS(corrected) | 260914_EX-korean-20252M_intake_audit.md | 260831 arbiter BF7 정정 반영 완료(60.4→60.0, 25→40), 현재 PASS |
| EX-science-20242M | 7 | 7 | 29 | PASS | 260914_EX-science-20242M_intake_audit.md | PyMuPDF dpi160, 2026-09-14 추가 감사, G4 p01 low는 표지 특성 |

- 전건 N=M=items, missing=[] duplicate=[] extra=[] BLOCKED=[] 누출 0건.
- 수정요청 잔여: 2건(위 science252M·social252M 1건씩, 이미 요청서에 체크박스 append됨) + korean252M은 260831 corrected로 해소되어 잔여 0. 금번 5건 추가 감사에서 신규 수정요청 0건.

NEXT: DONE — 13유닛 S2 정합성 감사 종료. 다음은 type-proposer 1차 분류이나, rev-arbiter ruling(key 2/2) 선행 필요. S3 진입 전 arbiter 판정 대기, 20242F·20252F 12유닛은 IMG 제공 대기.
