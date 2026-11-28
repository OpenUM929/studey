---
actor: mainloop
model_mode: astra-only
task: type_analysis_resume
target: 영어 유형 분석 미작성 4유닛 및 갱신안 1건
status: in-progress
updated: 2026-10-07
---

# 새 작성 세션 인계 — 유형 분석 미작성분

## 사용자 요청·실측
2026-10-07 「새로운 세션에서 유형 분석 하다가 멈춘것을 네가 진행해보자」.
기존 backlog WIP의 opus-only 작업 중 미작성분을 Codex/OMX astra-only로 이어가라는 요청으로 범위를 기록한다.
기존 Opus 미완 판정은 새 모드의 PASS 근거로 사용하지 않는다. 완료·승인된 정본만 일반 입력으로 소비한다.

기존 계획 output/261006 01~28 중 실제 파일 23개 존재. 없는 번호는 14,15,16,17,18(영어 레인)이다.
다른 7과목의 파일 존재는 확인했으나 내용 완결·카탈로그 반영 승인까지 확인한 것은 아니다. 이를 전부 완료라고 선언하거나 다시 작성하지 않는다.
이전 메인 WIP의 산출물 0건 문구는 현재 실측과 다르다. 해당 타인 WIP를 덮어쓰지 않는다.

| 유닛 | meta 선언 문항수(분석 커버리지 검증 전) | 현재 확인한 intake |
|---|---:|---|
| EX-english-20242M | 30 | 260914 Astra 감사 파일 PASS 존재 |
| EX-english-20252M | 32 | 260914 Astra 감사 파일 PASS 존재 |
| EX-english-20261M | 28 | 260909 정제 WIP의 S2 게이트 pending; PASS 미확인 |
| EX-english-20261F | 30 | 정해진 intake 경로에서 PASS 파일 미확인 |

합계는 meta 선언 120문항이다. 원본 기대 ID·중복·누락 대조 전 전수 커버리지 수치로 쓰지 않는다.

## 새 세션 실행 주문
- Session: NEW-CONTINUATION. 독립 감사가 아니라 작성 책임의 새 모드 승계다. 새 세션 ID는 아직 미확인; 이 파일 경로로 찾는다.
- 실행 모델은 호스트 runtime에서 gpt-6-astra 확인. 직접 순차 실행, 병렬 발주하지 않는다. 실제 발주가 필요하면 기존 예산·권한 게이트를 별도로 적용한다.
- AGENTS.md, CLAUDE.md, docs/MODEL_MODE_POLICY.md, .claude/agents/type-proposer.md를 읽고 새 작성 세션 WIP를 자기 소유로 생성한다. 본 파일은 읽기 전용 인계 입력이다.
- 먼저 기존 산출 파일 목록과 아래 입력 해시를 한 번 대조한다. 외부 변경 시 해당 범위만 재평가한다. 이미 끝난 다른 과목을 전수 재검증하지 않는다.
- 영어 20242M → 20252M → 20261M → 20261F 순으로 처리한다. 앞 두 유닛은 감사 원문·입력 버전 정합을 확인한 뒤 분석한다. 뒤 두 유닛은 다른 경로의 유효한 정합성 감사가 있는지 먼저 찾고, 없으면 .claude/agents/type-extractor.md의 정합성 감사 책임을 직접 수행한 뒤 분석한다. WIP·meta의 high 표기만으로 PASS를 대신하지 않는다.
- 정제는 사람이 한다. 기존 자료가 결손이면 해당 항목의 수정 요청만 내고 직접 재전사·렌더·corpus 원문 수정을 하지 않는다. 막힌 유닛 때문에 통과 가능한 유닛까지 중단하지 않는다.
- 허용 입력: 위 4개 유닛의 transcript/meta/verify_log와 실제 corpus/_images/<ID>/ 이미지, 해당 감사서, 영어 정본 카탈로그·COMMON_TYPES·CODE_REGISTRY·교육과정·루브릭의 승인 상태. 추세 비교는 승인 상태와 비교 범위가 확인된 자료만 사용한다.
- 산출: output/261007/의 새 번호를 착수 시 점유 확인해 배정하고, 유닛별 type_analysis 4건과 영어 catalog_update 1건을 작성한다. 파일명이 비어 있다고 기존 예약 번호나 기존 문서를 덮어쓰지 않는다.
- 스키마: 문항별 해부·배정/BLOCKED·원문 줄/페이지; 기대/관측/중복/누락/추가 ID 실검사; 유형 정리·관측 축 2개·함정·출처축 중요도; COMMON_TYPES 비교; 비교 가능한 추세; 카탈로그 갱신안·HARVEST/EXTRACTION 초안·열린 질문.
- 유형 판단 verify_log 행은 역할이 허용한 classify/merge/grade만 실제 수행분에 대해 단일 소유자로 append한다. 중복 append를 피한다. 승인 없는 카탈로그·공유 정본 수정, 보호 자·게이트 수정, 타인 WIP 변경, 커밋은 금지한다.
- 난도 §0의 독립 승인 대기는 별도 문제다. 발상·최단 풀이를 분석하되 잠정 Tier를 확정하지 않는다. 적용 불가인 난도 주장만 BLOCKED로 분리한다.
- 검증: 각 유닛 transcript에서 기대 문항 ID를 다시 도출하고 실제 배정 ID와 집합 대조; missing/extra/duplicate 및 잘못된 페이지 인용은 통과로 숨기지 않는다. 실제 명령·출력·배정/BLOCKED 수를 기록한다.
- 종료: 유닛별 산출·추적 기록·ID 검증이 완료됐거나, 안전한 작업을 모두 수행한 뒤 필수 입력/권한/자원 차단일 때. 파일 생성 자체를 분석·승인 완료로 부르지 않는다.
- 완료 후 목적지: 새 작성 세션 STAY. 결과 파일 경로·검증 결과·남은 질문을 사용자에게 보고하고, 사용자 확인 후 허용된 정본 반영을 이어간다. 이전 지침 수정 세션으로 돌아와야 할 필요는 없다.
- 회신 경로: 새 세션이 analysis/rev/261007_english_resume_return.md에 실제 산출 경로·모드·검증 결과·미결 질문을 기록한다(존재하면 덮어쓰지 말고 새 경로를 보고). 이 회신은 작성 결과이지 독립 판정이 아니다.

## 인계 입력 해시 (최초 재개 때 한 번 대조)
| 경로 | sha256 |
|---|---|
| analysis/wip/mainloop_261006_propose_backlog.md | 022c74b4cc8f0d50a951db474ee12bff2eae5fd2c1409e2fde6aaa22fab236f7 |
| .claude/agents/type-proposer.md | 5e1f3158b419252e26361b98f1208d4f5aa0b6e4a20e2da8ea02ddca352093bf |
| corpus/EX-english-20261M/transcript.md | e405ec140cbcfb28ab3e630446e1d6f327a65c66312b81d252dea5db28ef23d6 |
| corpus/EX-english-20261M/meta.yml | c846c971bbac06c7ed32c3b033286e2b506479758eac465a7a4f378058c4ba70 |
| corpus/EX-english-20261F/transcript.md | 541e0d5a4a47e9288f778f544cb1e5beee3c7918060a3e5e01346b027ef18ae6 |
| corpus/EX-english-20261F/meta.yml | 1480a39b1e35f08da9dc2135699e653f93c57b110635eec7f81e2afb5b413217 |
| corpus/EX-english-20242M/transcript.md | 9867e48257e80e2a99fe35b804ea2c8fbd9471b1415254346892da1ed92770ed |
| corpus/EX-english-20242M/meta.yml | cd8d54d7d9ebbff7999ae62134e666284e52798cf8a4a3dece57548c7fdbbc3f |
| corpus/EX-english-20252M/transcript.md | 689ab514074f52b35f0fc501ca69152a9d4b4fd368888fca7c4eb836085d80bb |
| corpus/EX-english-20252M/meta.yml | c7f2eaf699e5f5ff2b2cdcfb4d41672ddf8cdf8e69c5f300db2d3727fe161e83 |
| analysis/refine/260914_EX-english-20242M_intake_audit.md | 99d5c8f52130def14c58d8e87def0d3363c9ddf00c675b270a9411b19354520b |
| analysis/refine/260914_EX-english-20252M_intake_audit.md | 6585dcc8c08fece3e0847202832354e5c822b360440bea9ba65508ba0c502f27 |

NEXT: 새 Astra 작성 세션에서 해시/산출 충돌을 한 번 확인한 뒤 EX-english-20242M의 기존 정합성 감사 원문과 입력 정합부터 확인하고 유형 분석을 시작한다.
