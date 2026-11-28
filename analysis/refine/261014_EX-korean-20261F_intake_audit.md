---
actor: type-extractor (main-loop direct, current-model)
unit: EX-korean-20261F
date: 2026-10-14
verdict: PASS(BLOCKED 23)
---

# S2 정합성 감사서 — EX-korean-20261F (2026-1F 공통국어1)

## A 완비

- 명령: `corpus/_images/EX-korean-20261F/` 목록 + PNG 헤더 검증 + `meta.yml` 6필드 확인 + `verify_log.tsv` 행수 + `transcript.md` 존재
- 출력: `p01~p12.png` 12건 전부 유효 PNG (upright, dpi 160, 90도 회전 보정) · `transcript.md` 존재 ·
  `verify_log.tsv` 26행 존재(헤더 제외, transcribe + corrected — classify/merge/grade 없음, 순수 전사 단계) ·
  `meta.yml` 6필드 전부 값 채움 (`transcribed_at` 2026-10-14 · `render_dpi` 160 · `confidence` low · `pages` 12 · `items` 36)
- 표지 선언 본문 11쪽 + 표지(p01) = 이미지 12면 — 일치.
  `pages=12`은 물리쪽수(표지 포함), 본문 11쪽과 대응.
- 판정: 통과 (단 아래 B/C의 BLOCKED 제외)

## B 전수 대조 (원칙 11-a)

- 명령: 표지(p01) 선언 판독 + 전사 문항 ID 목록화 + 배점 합산
- 출력:
  - N(표지 선언): 선택형 30 + 단답형 6 = 36문항, 총 11쪽
  - M(전사 ID — 부분 포함): 선택형 6~9·13~16·19·24~26(부분 12) + 단답형 1(부분)
  - `meta.yml: items` = 36 → N = items, M ⊂ N, missing=[선택형 1~5(p02)·10~12(p04)·17·18(p06)·20~23(p08)·27~30(p10·p12)·단답형 2~6] duplicate=[] extra=[]
  - 배점 합계: OCR 파편·자릿수 추정 다수로 합산 검증 불가 — ⚠️미확인 (배점대는 확인된 문항에 한해 transcript에 기록)
- 판정: 전수 일치이나 BLOCKED 23건 제외 — PASS(BLOCKED 23)

## C 유형 정보 충실도 (§2-b, 원칙 13-a)

- 발문 요구 행동: 확인된 문항은 verbatim 확보. 파편 구간은 [판독불가] 표기, 추정 표기 분리.
- 수식·식 구조와 표기: 수학·과학·정보 식부는 OCR 오인 다발(x·y·2·− 등)로 전체 미확정 취급.
- 조건 박스·선택지 구조: 확인된 문항은 구조 확보(5지선다/합답형/빈칸). 파편면은 BLOCKED.
- 자료 공유: 동일 자료 문항군은 transcript에 연속 배치, 귀속 미확정은 명시.
- 배점대: 확인된 문항의 [N점] 표기 확보. 자릿수 추정(3.4점 등)은 추정 표기.
- 현대산문 2건 §2-a 적용(전문 생략, 이미지 링크 + 구조 사실 + 지시문).
- 판정: 확인 구간 내 유형 정보 확보, 미확보 구간은 BLOCKED로 격리 — S3 분모는 M(확인)으로만 잡는다.

## D 누출·예외·기록

- 분류 판단 없음: 전사본 grep 결과 유형ID·변형축·함정·Tier·정답 판정 없음 ("분류 판단 없음" 선언행만 검출) — 1차 정제 준수.
- 예외: 파일명 '중간' vs 표지 '기말' 충돌 — 표지 선언 채택, 2026-1F 확정, ID 정정. 13번 번호 미표시. 7·8·9·26번 배점 자릿수 추정.
- 기록: verify_log actor=`refiner-ai`(reason에 도구·모델명) · meta.yml `method`에 도구·모델·예외 승인 명시 · `scope: partial`.
- 전사 주체: 로컬 OCR(Windows OCR ko) + 현 세션 모델 조립, vision 미검증 — 사용자 명시 지시(261014) MODEL_MODE_POLICY §2(c) 예외 승인.

## 판정

- **PASS(BLOCKED 23)** — 산출물 4종 완비, N=M+missing 대조 완료, 누출 없음. BLOCKED 23건은 미출제가 아니라 판독 불가이므로 유형 빈도·중요도 산정에서 제외하고, 확인된 M 문항만 S3 분모로 사용한다. 분류(PROPOSE) 진입은 본 게이트로 가능하나 BLOCKED 문항은 대상에서 제외한다.
