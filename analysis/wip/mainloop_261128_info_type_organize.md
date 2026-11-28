---
actor: mainloop
task: 261128 정보 문제은행 유형 정리 (EX-info-20252F 1차 분류 + 은행 263문항 유형 배정 제안)
target: output/261128/261128_01_EX-info-20252F_classification.md · output/261128/261128_02_info_bank_type_proposal.md
status: done
updated: 2026-11-28
---

사용자 지시(261128): "이번 문제 유형을 잘 정리해줘 — C:\dev\study의 지침에 따라 정보들을 정리해줘".
적용 지침: CLAUDE.md 원칙 1(분류는 1차 정제물 근거)·3(append-only)·8(정본 직접 수정 금지 — 제안서만)·9(비가역 ID 선행 등록)·13(유형은 구조로) ·
docs/templates/CLASSIFICATION_TEMPLATE.md · .claude/agents/type-proposer.md(메인 루프 직접 수행, 라벨 도용 금지).
기준선: output/260902/EX-info-20252F_classification.md 는 25행 전부 `L?`·GAP 스텁(템플릿이 막으려던 실패형) → 실제 분류가 델타.

| no | 범위 | state | 산출물 | 비고 |
|---|---|---|---|---|
| 1 | 기준선 확인(카탈로그 IN-01~26, 260902 스텁, transcript sha fe07ad3612ce 360행, meta items 25) | done | — | 25문항 코드 실행 실측 완료 |
| 2 | EX-info-20252F 25문항 1차 분류 + TSV 2종 | done | output/261128/261128_01_EX-info-20252F_classification{.md,_items.tsv,_types.tsv} | 기존 10 + GAP 15(6그룹), check_classification PASS |
| 3 | 신규 유형 초안(IN-27~32 가안) | done | 261128_02 §2 | 축·함정은 2025-2F 실물만 |
| 4 | 은행 263문항 → 유형 배정표 | done | 261128_02 §4 + _items.tsv(263행) | 기존 87 · 신규 109 · 교과후보 67, 규칙 + 재검토 override 50 |
| 5 | 결정 요청(사용자) | done | 261128_02 §6 D1~D6 | 정본 미수정 확인(git status analysis/catalog·tools·corpus 변경 0) |
| 6 | 사용자 승인 반영(D1·D2·D3·D5): info.md·CODE_REGISTRY·EXPECTED·index.tsv(163행 --check 경고 0)·TYPE_CATALOG·curriculum·EXTRACTION_LOG #62·HARVEST_LOG·REV_LOG, 은행 type_map.tsv + build.py all(fail 0) + quiz.py | done | 위 정본들 · output/261128/_build/type_map.tsv | check_assurance_contract 11 FAIL은 전부 기존(타 WIP·rubric 자 게이트) |
| 7 | D4 교과서 정제 — ID 선행 등록(CODE_REGISTRY 이력) · origin_data/SUP-info-2026-03 20장 복사 · corpus/_images pNN 20장(폭 1600) | done | origin_data/SUP-info-2026-03 · corpus/_images/SUP-info-2026-03 | |
| 8 | 전사 p01~p05 | done | corpus/SUP-info-2026-03/transcript.md | p04 = p03(013쪽) 중복 촬영 |
| 9 | 전사 p06~p10 | done | transcript.md | 054~058·061쪽 스캔 없음 관측 |
| 10 | 전사 p11~p15 | done | transcript.md | 066~102쪽 스캔 없음 관측, p13 답란 6칸 |
| 11 | 전사 p16~p20 + meta.yml·verify_log | done | corpus/SUP-info-2026-03/{transcript.md,meta.yml,verify_log.tsv} | items 6(p13), 중복 p04 |
| 12 | 교과서 1차 분류 → 교과후보 정식화 제안 | done | output/261128/261128_03_SUP-info-2026-03_classification.md | 6/6 → IN-32, 교과후보는 문항 실물 없음 → (A) 시연 신설 vs (B) 유지 결정 대기 |

| 13 | D7(A) 반영: IN-33~38 시연 신설·IN-32 근거 누적·curriculum·scope·HARVEST·REV_LOG·index(169행 경고 0)·type_map·build all(fail 0)·quiz | done | 위 정본 · output/261128 | |

NEXT: 없음 — 남은 사용자 결정: D6(IN-27 주유형 보강), 미등록 origin_data/25년_2학기_1학년_중간_정보교과서(33장) 처리
