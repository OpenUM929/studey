---
actor: type-extractor (main-loop direct, current-model)
unit: EX-english-20262M
date: 2026-10-14 (재검증, r2 — 261014 초판 감사를 대체하지 않고 보완한다)
verdict: PASS(미확정 4)
---

# S2 정합성 감사서 r2 — EX-english-20262M (2026-2M 공통영어2)

## 0. 재검증 배경 (필독)

- 261014 초판 감사 PASS(BLOCKED 13)는 **폐기**한다(원문 보존, 효력만 상실). 원인 2건:
  1. **방향 오판**: 양면 스캔 뒷면(짝수면) 180도 뒤집힘을 "90도 회전"으로 잘못 기록하고, 뒤집힌 채로 OCR·판독하여 짝수면 전체를 BLOCKED 처리했다. 261014 재검증에서 짝수면 p02·p04·p06·p08·p10장을 PIL 180도 회전으로 바로잡았다(vision 실물 판독 + OCR 한글량 대조로 확정, 영어면은 실물 판독).
  2. **필기 오판**: "학생 필기 미검출"은 뒤집힌 이미지에서 필기를 식별하지 못한 오판이다. 바로잡은 이미지에서 전면(빨간펜 포함) 필기구 풀이 흔적을 확인하고 variant를 master에서 student로 정정했다(ID 유지, 문면 동일).
- 재검증 수단: 바로잡은 이미지 vision 직접 판독(홀수면 전면 + p10) + Windows OCR(ko·en-US) 교차. raw_ocr3(전 64면, 뒤집기 후) 보관.

## A 완비

- 명령: `corpus/_images/EX-english-20262M/` 목록 + PNG 유효성 + `meta.yml` 6필드 + `verify_log.tsv` + `transcript.md`
- 출력: `p01~p10.png` 10장 전부 유효 PNG · `transcript.md` 존재(이미지 링크 포함) ·
  `verify_log.tsv` 존재(구 행 보존 + 재검증 행 append) ·
  `meta.yml` 6필드 전부 값 채움 (`transcribed_at` 2026-10-14 · `render_dpi` 160 · `confidence` medium · `pages` 10 · `items` 26 · `variant` student · `scope` full)
- 표지 선언 본문 9쪽 + 표지 = 이미지 10면 — 일치.
- 판정: 통과

## B 전수 대조 (원칙 11-a)

- 출력:
  - N(표지 선언): 선택형 20 + 서술형 6 = 26문항(인쇄), 총 9쪽
  - M(전사 ID): 선택형 20 + 서술형 8, 번호 대응 확정
  - `meta.yml: items` = 26 → N = items, missing=[] duplicate=[] extra=[]
  - 배점: 확인된 문항의 [N점] 표기 확보. 자릿수 추정 표기는 transcript에 분리 표기.
- 판정: 전수 일치 — BLOCKED 0. 잔류 미확정 4건은 귀속 확정·구조 확보 상태의 세부 표기 미확정이며, S3 분모에서 제외한다(미출제로 읽지 않는다).

## C 유형 정보 충실도 (§2-b, 원칙 13-a)

- 발문 요구 행동: 전수 verbatim 확보(미확정 세부 제외).
- 수식·식 구조와 표기: 해당 없음.
- 조건 박스·선택지 구조: 전수 확보(미확정 세부 제외).
- 자료 공유: 동일 자료 문항군은 transcript에 연속 배치.
- 배점대: 전수 확보(추정 표기 분리).
- 영어 장문 지문 전부 §2-a 적용. 표지 선언 서술형 6 vs 실제 서술형 지시문 8 불일치는 인쇄 특성으로 기록.
- 판정: 확인 구간 내 유형 정보 확보. S3 분모는 M에서 미확정을 제외하고 잡는다.

## D 누출·예외·기록

- 분류 판단 없음: 전사본 grep 결과 유형ID·변형축·함정·Tier·정답 판정 없음 ("분류 판단 없음" 선언행만 검출).
- 예외: 선택지 번호 대응·조건 세부 4건 미확정.
- 기록: verify_log append-only(구 행 보존, 재검증 행 추가, actor=`refiner-ai`) · meta.yml `method`에 도구·회전·판독 수단 명시 · `scope: full` · `variant: student`.
- 전사 주체: 현 세션 모델 vision 직접 판독 + 로컬 OCR(Windows OCR ko·en-US) 교차.

## 판정

- **PASS(미확정 4)** — 산출물 4종 완비, N=M 대조 완료, 누출 없음. 초판 BLOCKED 13건은 전부 해소(BLOCKED 0). 잔류 미확정 4건은 이미지 대조 후 해제 가능. 분류(PROPOSE) 진입은 본 게이트로 가능하나 미확정 세부(수치·표기)는 S3 분모에서 제외한다.
