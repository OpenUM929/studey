---
title: 지침 정당성·서브에이전트 페르소나 점검 및 개편 초안
date: 2026-10-06
author: 메인 루프 (Claude Code, Opus) — 사용자 요청 「지침의 정당성과 페르소나 점검」
reviewer: unset
grade: proposal
scope: CLAUDE.md · .claude/agents/item-writer.md · .claude/agents/type-proposer.md · DIFFICULTY_RUBRIC Tier 정의 · 검토 흐름
status: A1~A7 승인·반영(261006) · A6 rev-arbiter 키 대기 · A8 미결
---

# 지침 정당성·서브에이전트 페르소나 점검

## 0. 결론

시스템이 **문항 품질이 아니라 절차 준수 증거를 측정**하도록 진화했다. 규칙은 사고마다 한 줄씩 추가되었고
(CLAUDE.md 날짜 신설·개정 24건, 사고 근거 인용 13건) 개별로는 정당하지만, 누적되어 출제·분석 본업을
맥락과 주의에서 밀어냈다.

## 1. 증거

| # | 관측 | 근거 |
|---|---|---|
| E1 | 정보 A/B 50문항, 15시간+ 소모, 신규 수정·배포 0개. 원인 1순위 「주변 시스템 정비를 계속 선택」 | `output/260912/rev/260912_11_info_ab50_delay_cause.md` |
| E2 | `output/260912/rev/` 파일 52개(patch·checkpoint·manifest·regression_test·session_prompt) | `ls output/260912/rev \| wc -l` = 52 |
| E3 | 문항 본문을 JSON→Python 템플릿으로 조립, 채점기준 50개 동일 문장 | `output/260912/260912_info_ab50_build.py`; 감사 G2 |
| E4 | 코드 블록 50개가 이전 세트와 AST 동일, A형 25문항 중 「미달」 19(명백한 미달 2) | `output/260912/rev/260912_17_info_ab50_quality_return.md` §1·§2 |
| E5 | 분류의 Tier를 배점만으로 판정(3.0=T1 … 3.7=T4) | `output/260902/EX-math2-20252M_classification.md` §1 머리 |
| E6 | item-writer는 실제 기출 열람 금지 — 카탈로그 한 줄 요약만 봄 | `.claude/agents/item-writer.md:33`, `CLAUDE.md:31` |
| E7 | type-proposer 절차에 추세(연도 비교) 단계 없음 — 원칙 13의 목적함수와 불일치 | `.claude/agents/type-proposer.md` Procedure 1~8 |
| E8 | 지침 총량 약 400KB; 13개 에이전트 모두에 같은 「260914 단일 모델 모드」 블록 복제 | `wc -c`; `grep -l "260914 사용자 우선 지침" .claude/agents/*.md` = 13 |
| E9 | REV_LOG·`_index.md` 일부 행이 `??`로 인코딩 손상 | `analysis/REV_LOG.md` 말미 260915 행, `analysis/rev/_index.md` 260910 행 |

## 2. 원인

1. **맥락 과밀** — item-writer는 문항 1개를 쓰기 전에 ~200KB를 읽는다. 대부분 절차다.
2. **페르소나에 전문성이 없음** — 「출제 전문가」 한 줄 뒤에 WIP·원장·모델 정책. 품질 규칙은 금지형뿐이고,
   「발상부터 설계」 같은 적극적 방법과 실제 모범 문항이 없다(E6).
3. **자가 엉뚱한 것을 잼** — Tier = 배점 비율 r(E5). 발상(DF5)은 보조 열.
4. **분석에 추세가 없음**(E7) — 분류가 라벨 대조로 축소된다.
5. **검토가 품질을 올리지 못하고 재작업을 낳음** — 7단계 게이트, 보고 전용·체크박스 승인 구조.
   검토자가 대안 문안을 줄 수 없고, 작가는 애초에 좋은 문항을 만드는 방법을 받지 못했다.

## 3. 초안 (이 폴더 `analysis/rev/261006_drafts/`)

| 초안 | 정본 | 크기(정본 → 초안) | 핵심 변화 |
|---|---|---|---|
| `CLAUDE.lean.md` | `CLAUDE.md` | 48,089 B → 7,039 B | 출제·분석 헌법만. 원칙 8~12·회람·공통 실행 규격은 `docs/GOVERNANCE.md`로 원문 이관 |
| `item-writer.md` | `.claude/agents/item-writer.md` | 13,618 B → 6,922 B | 발상 우선 설계 6단계, 실제 기출 2~3문항 열람, 설계 메모(핵심 발상·막은 우회로), 템플릿 조립 금지, 문항별 채점기준 |
| `type-proposer.md` | `.claude/agents/type-proposer.md` | 13,261 B → 4,833 B | 문항별 해부(주어진 것·요구 행동·골격·변별 지점), 발상 기준 Tier, **추세 분석 필수 섹션** |

## 4. 승인 요청

- [x] **A1** `CLAUDE.md`를 `CLAUDE.lean.md`로 교체하고, 현행 원칙 8~12·공통 실행 규격 ①~⑥·회람 규격 원문을 `docs/GOVERNANCE.md`로 이관(삭제 없음)
- [x] **A2** 원칙 1 개정 — 출제 시 해당 유형의 실제 기출 2~3문항(`corpus/<ID>/transcript.md` 해당 문항만) 열람 허용
- [x] **A3** `.claude/agents/item-writer.md`를 초안으로 교체
- [x] **A4** `.claude/agents/type-proposer.md`를 초안으로 교체 (추세 분석 필수화)
- [x] **A5** 검토 흐름 압축 — 생성 직후 깨끗한 컨텍스트 1회(맹목 풀이+품질 통합), 수정은 바뀐 문항만 재검증, t1⇄t2 루프·arbiter는 분쟁 시에만. 검토자가 수정 문안을 제시 가능
- [x] **A6** `DIFFICULTY_RUBRIC.md` Tier 정의를 r(배점) 주 기준 → 「필요 발상 + 최단 풀이」 주 기준, r은 참고 지표로 (two-key 대상 — 사용자 결정)
- [x] **A7** 나머지 11개 에이전트 정의에서 복제 블록(모델 모드·WIP·HOLD)을 제거하고 `docs/GOVERNANCE.md` §부록 참조 한 줄로 대체
- [ ] **A8** 인코딩 손상 행(E9) 원인 조사 — 행 삭제 없이 정정 행 추가

동반 갱신(원칙 10): A1·A3·A4·A7 적용 시 `AGENTS.md` · `analysis/REV_GUIDE.md` §5 배우 표 ·
`tools/check_assurance_contract.py`(규정 도달 검사가 이관된 문구를 찾지 못해 실패할 수 있음)를 함께 점검한다.
