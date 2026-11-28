---
actor: type-extractor (main-loop direct, astra-only)
unit: EX-english-20242M
date: 2026-09-14
verdict: PASS
---

# S2 정합성 감사서 — EX-english-20242M (2024-2M 영어)

## A 완비

- 명령: `corpus/_images/EX-english-20242M/` 목록 + PNG 헤더 검증 + `meta.yml` 6필드 확인 + `verify_log.tsv` 행수
- 출력: `p01~p13.png` 13건 전부 유효 PNG (1518x2150, dpi 184) · `transcript.md` 존재 ·
  `verify_log.tsv` 8행 존재(헤더 제외 8, 전부 transcribe — classify/merge/grade 없음, 순수 전사 단계) ·
  `meta.yml` 6필드 전부 값 채움 (`transcribed_at` 2026-08-27 · `render_dpi` 184 · `confidence` high · `pages` 13 · `items` 30)
- 표지 선언 총 12쪽 + 표지(p01) = 이미지 13면(p02 [12-1] ~ p13 [12-12] + p01 표지) — 일치.
  `pages=13`은 물리쪽수(표지 포함), 본문 12쪽과 대응.
  PDF화본 부재는 S1 step 0 잔여, bindata 6파일 유지.
- 판정: 통과

## B 전수 대조 (원칙 11-a)

- 명령: 표지(p01) 선언 판독 + 전사 문항 ID 목록화 + 배점 합산
- 출력:
  - N(표지 선언): 선택형 24 + 서답형 6 = 30문항, 총 12쪽
  - M(전사 ID): 선택형 1~24 연속(결번·중복 0) + 서답형 1~6 연속(결번·중복 0) = 30문항
  - `meta.yml: items` = 30 → N = M = items, missing=[] duplicate=[] extra=[]
  - 배점 합계(인쇄값 그대로 합산 검증):
    선택형 3.1+3.3+2.8+2.8+2.6+2.7+2.7+2.6+2.6+3.1+2.6+2.5+2.5+2.9+3.1+2.5+2.5+3.2+2.9+3.5+3.5+3.1+3.4+3.5 = 70.0점,
    서답형 4+6+6+4+6+4 = 30점, 합계 100.0점 — verify "문항 계수 대조" 행에서 `70.0+30.0=100.0 산술 일치, 오차 ±0`으로 확정
  - 지면 대조: p01 [12 - 4] 쪽번호, p02 2번 표 2개+대화 표 1개 등 구조가 transcript 블록과 일치
- 판정: 통과

## C 유형 정보 충실도 (원칙 13-a, 전 문항 이미지 대조)

- 명령: p02(선택형 1~10) · p03(11~18) · p04(19~24) · p05~p13(서답형 1~6) 육안 대조 — verify transcribe 3~9행이 전 구간 축자 전사 증거
- 출력:
  - 발문 요구 행동 전부 일치 ("가장 적절한 것은/옳지 않은 것은/순서로/삽입문 위치/빈칸" + 배점 문항 끝 대괄호)
  - 자료 제시 방식 일치: 지문 전문·<보기>·선택지 표·밑줄(ⓐⓑⓒⓓ)·순서번호(①②③④⑤) 전부 이미지와 동형, 철자·구두점·밑줄 원문 그대로 보존
  - 이미지 6건 전부 해소: BIN0001(표지 로고, 24132) · BIN0002 Starry Night 도판(267174) · BIN0003 Seasons 도판(819054) ·
    BIN0004·BIN0005 대화 아이콘(문자 없음) · BIN0006 서답형6 회화 도판(6032214, hierarchical scale) — bindata 6/m=6·imgrefs 6, a=6 b=0, 미해소 0건
  - EQED 0건 — verify "HWP 원본 bindata와 변환 txt 대조 결과 EQED 수식 레코드 해당 없음 — 문자·이미지 손실 없음"
  - 서답형 조건 완전성: 서답형1 빈칸(A)(B)(C)(D) 4개·조건 2개, 서답형2 16단어 영작·필수 6단어, 서답형3 구동사 3칸,
    서답형4 기후위기 지문+질문[A], 서답형5 가정법 (1)(2)(3), 서답형6 원근법 지문+그림 평가(A)(B) — transcript와 이미지 정합
  - 관측 (차단 아님): 없음
- 판정: 통과 (BLOCKED 0건)

## D 누출·예외

- 명령: 전사본 내 `유형ID / Tier / TRAP / DF[0-9] / H6` grep + pNN 개수
- 출력: 전부 0건 (python grep `leaks:none`) · pNN 13건
- §2-a: 해당 없음 — 영어 지문(Andy Warhol·Cartier-Bresson·기후위기 등)은 학교가 제시한 **자극**으로 전문이 문항의 일부로 인쇄된 사실 그대로 전사됨.
  분류 판단 금지 준수 — transcript 내 유형ID 부여 없음.
- 판정: 통과

## 판정

- **PASS** — N=30 M=30 missing=[] duplicate=[] extra=[] BLOCKED=[] 수정요청 0건
- 다음: `type-proposer` 1차 분류 진입 가능 (arbiter 판정 후)
