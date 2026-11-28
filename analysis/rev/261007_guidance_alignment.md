---
title: 지침·페르소나 재감사 반영 및 남은 독립 판정 요청
date: 2026-10-07
author: 메인 루프 (Codex/OMX = gpt-6-astra)
reviewer: unset
grade: proposal
model_mode: astra-only
status: 비보호 지침 반영·자기검사 완료 / 보호 자 독립 판정 대기
---

# 261007 지침·페르소나 연결부 수정

## 0. 승인과 범위

사용자 승인: 이 세션의 재감사 결과에 대한 「전체 수정 작업 진행해줘」(2026-10-07).
작성 세션: `01a113dc-b41d-7491-9a0a-64bd1e75c810`; host turn_context에서 model=`gpt-6-astra`, effort=`low` 확인.
메인 루프가 직접 반영했다. 독립 t1/t2/arbiter 또는 팀 실행을 주장하지 않는다.
발주 잔여 예산 측정 수단을 확인할 수 없어 dispatch fail-closed로 미발주했다. 자의 두 번째 키는 대행하지 않는다.

## 1. 실제 반영

| 재감사 지적 | 반영 | 파일 |
|---|---|---|
| 잠정 난도 기준의 확정 시행 | 역할별 Tier 복제표 제거, 승인된 적용 기준 참조. 잠정 §0은 제안으로만 사용하고 충돌한 난도 판정만 차단 | CLAUDE.md, AGENTS.md, GOVERNANCE.md, ITEM_DELIVERY_WORKFLOW.md §0, item-writer/type-proposer/solve-back-verifier/item-quality-auditor |
| 작성·감사의 함정 계약 불일치 | 자기 유형의 승인된 함정으로 작성. 미등재 기출 함정은 보완 후보; 기존 V1 3치·차단 기준 유지 | item-writer, ITEM_DELIVERY_WORKFLOW §0 |
| 신규성 비교 범위 불일치 | 같은 과목 전체 세트의 동일 경로·버전 목록 제공, 관련 원문 대조. 감사는 목록 완비성도 확인 | item-writer, item-quality-auditor, ITEM_DELIVERY_WORKFLOW §0 |
| 유형 분석 필수 산출 누락 | 문항 ID·transcript 줄·실제 페이지, 관측 축 최소 2개와 근거, classify/merge/grade append 책임 복원. 근거 부족은 BLOCKED | type-proposer |
| 수정 문항만 재검증하는 사각 | 변경 문항 재풀이 + 누설·중복·공유자료·분포·총점·ID·파생본 영향 검사. 무변경 증명 있는 PASS만 이월 | CLAUDE.md, REV_GUIDE §3-b, ITEM_DELIVERY_WORKFLOW §0-a, 검증·배포 역할 |
| 이전 검토 흐름 잔존 | 기본 흐름을 통합 검증→수정·영향 검사→사용자 확인으로 단일화. rev-*는 분쟁·명시 검토, 자 two-key는 유지 | REV_GUIDE, README, rev-*, type-extractor, set-release-manager |
| 모든 문항을 고난도로 만드는 페르소나 | 목표 수준·학습 목적 우선. T1/T2의 정형 풀이를 일부러 봉쇄하지 않음. 최고 난도와 보강 사다리 구별 | item-writer, item-quality-auditor V4 |
| 운영 공통 누락 | 13개 역할이 GOVERNANCE §부록 A만 읽도록 연결. 네 줄 지도+Session을 통일 | .claude/agents/*.md, GOVERNANCE §부록 A |

추가 연결 수리: 새 창작 세트의 기대 ID를 기출 예시 수와 혼동하지 않게 맹목 풀이 coverage 설명을 구분했다.
맹목 답안 전수 고정 전에 답지를 열어 개수를 세지 않으며, 프롬프트 누출을 무시하는 것으로 독립성을 회복했다고 주장하지 않는다.
AUTHORING_GUIDE §1의 기존 sidecar·교체 동반 갱신 의무도 item-writer 입력에 연결했다.
별도 `정본` 등급의 승인 조건은 변경하지 않았다. 일반 배포에 그 별도 절차를 자동 추가하지 않도록 분리했다.

변경한 지침·역할은 20개(상위/동반 문서 7개 + 역할 13개). 과거 감사서·코퍼스·문항·타인 WIP는 수정하지 않았다.
GOVERNANCE §B의 과거 전문은 수정하지 않았다. 커밋하지 않았다.

## 2. 검증 증거와 한계

- 변경 범위 검사(`python -`, UTF-8): 필수 문구 대조 31건, 역할 13개 운영 연결, 보호 파일 4개 SHA-256 무변경, 경고 0, exit=0.
  이는 문서 연결 자기검사이지 독립 내용 감사 또는 자의 유효성 판정이 아니다.
- `git diff --check -- CLAUDE.md AGENTS.md README.md docs/GOVERNANCE.md docs/ITEM_DELIVERY_WORKFLOW.md analysis/REV_GUIDE.md analysis/catalog/AUTHORING_GUIDE.md .claude/agents`: 출력 0줄, exit=0.
- `python tools/check_assurance_contract.py`: exit=1, `assurance-contract: 14 failure(s)`.
  직전 재감사와 동일한 실패 목록이며 새 문서 연결 실패는 없다. 전체 PASS로 보고하지 않는다.
- `python tools/regen_rubric_values.py`: exit=1. 원인: `len(strata) != 4`에서 실제 6계층(F/M × 2024/2025/2026)을 거부.
  이 조기 종료 때문에 검출력·stale 판정까지 도달하지 못했다. 자가 실제 stale임을 확정한 결과는 아니다.

| 기존 실패 대상 | 실패 메시지 수 | 처리 |
|---|---:|---|
| analysis/wip/260910_astra_fallback_policy_proposal.md | 2 | status pending, NEXT 부재; 타 소유 WIP 보존 |
| analysis/wip/260910_info_astra_pilot_questions.md | 2 | status/NEXT 부재; 타 소유 WIP 보존 |
| analysis/wip/mainloop_260907_info_onboarding.md | 1 | status active; 기존 작성 작업의 상태를 추정하지 않음 |
| analysis/wip/RESUME.md | 2 | status/NEXT 부재; 타 소유 문서 보존 |
| analysis/wip/type-proposer_261006_info_type_analysis.md | 2 | status/NEXT 부재; 타 소유 WIP 보존 |
| analysis/wip/type-proposer_261006_science_2M.md | 2 | status DONE, NEXT 부재; 타 소유 WIP 보존 |
| ruler gate | 3 | 한 조기 종료에 따른 exit/검출력/stale 확인 실패; 보호 도구 미수정 |

## 3. 남은 작업 — 전체 완료가 아닌 이유

### R1. 난도 §0의 독립 승인과 재동결

사용자 키는 261006 A6에 기록돼 있으나 문서상 rev-arbiter 키 대기다. 실행자는 `REV_GUIDE.md` §5에 따라
자를 소비만 한다. 현 반영은 잠정 기준을 확정으로 사용하는 연결을 막은 것이며 새 Tier 기준의 최종 승인이 아니다.
독립 판정자는 실제 승인·서명 이력을 확인하고 적용 범위·이전 판정 재측정 범위를 결정해야 한다.

### R2. 재생성기 4계층 고정 가정

결정 요청: `tools/regen_rubric_values.py:84–85`의 상수 4를 상수 6으로 바꾸는 땜질 대신,
승인된 원자료 범위에서 기대 계층을 재도출해 누락·중복·추가를 검출하는 최소 수리를 판정할 것.
기존 검출력 fixture·허용목록·수용 기준을 약화하지 않는다. 실제 코드 반영은 두 키와 허용 쓰기 주체가 확정된 뒤에만 가능하다.
수리 후 `REV_GUIDE.md` §5-a 명령과 기대값(undetected=0, stale=0 lines=0 residual=0, 지적·경고 0)을 전부 재실행한다.
이번 조정자가 게이트를 자기 수정해 전체 PASS를 만들지 않았다.

### R3. 기존 WIP 6개

해당 작성 책임의 세션 또는 명시적으로 소유권을 인계받은 작성자가 실제 상태·NEXT를 확인해 고쳐야 한다.
지침 전체 수정 승인을 다른 작업의 완료 상태 추정·타인 WIP 재작성으로 확대하지 않는다. 이 11건을 무시하는 검사 예외도 추가하지 않았다.

## 4. 독립 판정 인계 — 복사 가능한 실행 주문

```text
과업: 261007 지침 정렬의 미결 R1·R2를 독립 판정한다. 이 단계는 코드 반영이 아니다.
lane/model: gpt-6-astra only; reasoning depth는 실제 런타임 관측값을 보고한다.
책임 지침: .claude/agents/rev-arbiter.md, analysis/REV_GUIDE.md §5·§6-d.
단위: R1 난도 승인 상태, R2 자 재생성기 결함의 2개 결정 단위를 한 묶음으로 판정; 동시 작성자 1명.
착수 전 실제 모델·깨끗한 컨텍스트·측정 가능한 발주 예산을 확인한다. 미확인 또는 부족이면 발주하지 않는다.
허용 입력: analysis/rev/261007_guidance_alignment.md(이 결정 요청),
analysis/rev/261006_01_guidance_audit.md(과거 사용자 승인 기록으로만),
analysis/REV_GUIDE.md, docs/MODEL_MODE_POLICY.md, .claude/agents/rev-arbiter.md,
analysis/catalog/DIFFICULTY_RUBRIC.md, tools/regen_rubric_values.py,
tools/measure_score_bands.py, tools/check_assurance_contract.py 및 그 도구가 직접 참조하는 원자료·서명 이력.
금지: 작성 세션 대화 전체 상속, 이 보고서를 독립 검증 결과로 재인용, 다른 모델의 미완 판정을 gate 근거로 소비,
원본·카탈로그·자·검사 도구·타인 WIP 수정, 커밋, 자의 기준 완화, t1/t2 수행 이력 날조.
산출: analysis/rev/261007_guidance_alignment_ruling.md 및 자기 WIP; REV_LOG에는 자기 판정 행만 순차 append.
형식: REV_GUIDE §6-d의 unit/verdict/grade/evidence/measured/closure/note 7열과 독립 실행 증거.
각 unit의 approve/revise-required/reject와 허용 반영 범위, 코드 수리의 실제 명령·기대 출력·경고 0·기대 카운트를 기록한다.
입력 해시는 이 보고서 §5와 대조하고 달라졌으면 재판정 범위를 명시한다. 미측정 증거는 PASS로 추정하지 않는다.
예산: 실측 가능한 예산 안에서 1회 묶음; 자원 소진 시 재호출·모델 교체 없이 자기 WIP에 완료 unit과 NEXT를 저장.
중단 조건: 판정 두 unit의 보고서 저장 또는 실제 필수 입력/권한/자원 차단. 구현·배포 완료를 선언하지 않는다.
완료 후 RETURN-AUTHOR: 작성 세션 01a113dc-b41d-7491-9a0a-64bd1e75c810.
복귀 메시지: analysis/rev/261007_guidance_alignment_ruling.md를 읽고 허용 범위만 반영하라.
재개: analysis/wip/mainloop_261007_guidance_alignment.md의 NEXT에서 회신 존재·완전성·승인 범위를 확인한다.
```

## 5. 기준선 해시

다음 네 파일은 이 작업 전후 SHA-256이 같다. 기존 사용자 수정이 있는 상태를 기준으로 측정했으며 Git HEAD와 같다는 뜻이 아니다.

| 입력 | sha256 |
|---|---|
| analysis/catalog/DIFFICULTY_RUBRIC.md | 93535b70c6f55ea2a27b23a28abb73d8c1fdd252eb0389b28a78300680db95a2 |
| tools/measure_score_bands.py | 0cf91284e2c1f7b1be4d94a09d641996614d65fa88fdf8444b9f9daa3958fe24 |
| tools/regen_rubric_values.py | 259bbfdfc3a6520efd7c2cf21c0d90ca1b24101e23db0d347300d9794a0ba975 |
| tools/check_assurance_contract.py | 0bf0fa8d770a351fb4a0be013cfa8bd25f74e30f614d5173d33e10caf89deee7 |

## history

- 2026-10-07: 사용자 승인 범위의 비보호 지침 반영. 자기검사와 기존 실패를 구분해 기록. 보호 자 판정·전체 계약 PASS는 미완료.
