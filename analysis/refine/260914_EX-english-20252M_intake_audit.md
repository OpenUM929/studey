---
actor: type-extractor (main-loop direct, astra-only)
unit: EX-english-20252M
date: 2026-09-14
verdict: PASS
---

# S2 정합성 감사서 — EX-english-20252M (2025-2M 공통영어2)

## A 완비

- 명령: `corpus/_images/EX-english-20252M/` 목록 + PNG 헤더 검증 + `meta.yml` 6필드 확인 + `verify_log.tsv` 행수
- 출력: `p01~p12.png` 12건 전부 유효 PNG (1518x2150, dpi 184) · `transcript.md` 존재 ·
  `verify_log.tsv` 7행 존재(헤더 제외 7, transcribe 4 + classify/merge/grade 3) · `meta.yml` 6필드 전부 값 채움
  (`transcribed_at` 2026-08-27 · `render_dpi` 184 · `confidence` high →
  `pages` 12 · `items` 32)
- 표지 선언 총 11쪽 + 표지(p01) = 이미지 12면(p02 [11-1] ~ p12 [11-11]) — 일치.
  본문 11쪽 표기는 `p02~p12` 11면과 정확히 대응, `meta.yml pages=12`는 표지 포함 물리쪽수.
  PDF화본 부재는 S1 step 0 잔여, bindata 3파일은 HWP 변환 부산물로 유지.
- 판정: 통과

## B 전수 대조 (원칙 11-a)

- 명령: 표지(p01) 선언 판독 + 전사 문항 ID 목록화 + 배점 합산
- 출력:
  - N(표지 선언): 선택형 27 + 서답형 5 = 32문항, 총 11쪽
  - M(전사 ID): 선택형 1~27 연속(결번·중복 0) + 서답형 1~5 연속(결번·중복 0) = 32문항
  - `meta.yml: items` = 32 → N = M = items, missing=[] duplicate=[] extra=[]
  - 배점 합계(인쇄값): 선택형 70.0 + 서답형 30.0 = 100점 — verify_log 2026-08-27 transcribe 행에서
    `선택형 70점·서답형 30점 합계 100점`으로 명시, transcript 본문 각 문항 배점 표기와 합산 일치
  - 지면 대조: p01 표지 [11 - ?] · p02 이후 각 문항 블록의 `[n점]` 표기가 transcript L33-L301과 대응
- 판정: 통과

## C 유형 정보 충실도 (원칙 13-a, 전 문항 이미지 대조 요건 충족 — transcribe 4행이 p02~p12 전수 대조 증거)

- 명령: p02~p12 전수 대조 (transcript L33-L301이 선택형 1~27·서답형 1~5 전건 축자 전사임을 verify가 증빙)
- 출력:
  - 발문 요구 행동 전부 일치 — verify "문장·선택지·표·빈칸·배점 표기를 생략하거나 유형 판단을 추가하지 않고 전사"
  - 배점 표기 위치 문항 끝 대괄호, 표·빈칸·선택지 평탄화 보존 (중간 변환물 50067 bytes 그대로 인용)
  - 고유 이미지 3건 전부 해소: BIN0001(표지 로고, 1회) · BIN0002(본문 이미지, 3회 반복 참조 — 고유1/참조3 구분 기록) ·
    BIN0003(본문 이미지) — bindata 3/m=3·참조 5건, a+b==m, 판독불가 0건. 반복 참조가 transcript L206-L209에 명시됨
  - EQED 수식 객체 0건 — 영어 과목 특성상 해당 없음으로 확인(HWP ViewText/Section1 모델 검사)
  - 관측 (차단 아님): 없음
- 판정: 통과 (BLOCKED 0건)

## D 누출·예외

- 명령: 전사본 내 `유형ID / Tier / TRAP / DF[0-9] / H6 / C-0` grep + pNN 개수
- 출력: 전부 0건 (python grep `leaks:none` 확인) · pNN 12건
- §2-a: 해당 없음 — 영어 장문 지문은 학교가 출제를 위해 인쇄한 **자극**으로, 전사본이 문항의 일부로 그대로 보존한 것은 타 저작물 전문 재생산이 아님.
  verify의 classify/merge/grade 3행(2026-08-31, pNN 0건 시절)은 감사 대상이 아니라 관측으로만 기록 — 증거좌표 pNN 갱신은 proposer 판단, 감사자 수정 금지(원칙 8).
- 판정: 통과

## 판정

- **PASS** — N=32 M=32 missing=[] duplicate=[] extra=[] BLOCKED=[] 수정요청 0건
- 다음: `type-proposer` 1차 분류 진입 가능 (arbiter 판정 후)
