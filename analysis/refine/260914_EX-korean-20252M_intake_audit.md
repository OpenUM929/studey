---
actor: type-extractor (main-loop direct, astra-only)
unit: EX-korean-20252M
date: 2026-09-14
verdict: PASS (corrected — 260831 arbiter BF7 반영 완료)
---

# S2 정합성 감사서 — EX-korean-20252M (2025-2M 공통국어2)

## A 완비

- 명령: `corpus/_images/EX-korean-20252M/` 목록 + PNG 헤더 검증 + `meta.yml` 6필드 확인 + `verify_log.tsv` 행수
- 출력: `p01~p16.png` 16건 전부 유효 PNG (1518x2150, dpi 184) · `transcript.md` 존재 ·
  `verify_log.tsv` 11행 존재(헤더 제외 11: transcribe 7 + classify/merge/grade 3 + corrected 1) ·
  `meta.yml` 6필드 전부 값 채움 (`transcribed_at` 2026-08-27 · `render_dpi` 184 · `confidence` high · `pages` 16 · `items` 32)
- 표지 선언 총 15쪽 + 표지(p01) = 이미지 16면(p02 [15-1] ~ p16 [15-15]) — 일치.
  `pages=16`은 물리쪽수, 본문 15쪽과 대응. `items=32`는 transcript·verify가 확정.
  PDF화본 부재는 S1 step 0 잔여.
- 정정 이력: 2026-08-31 corrected 행이 `transcript.md:36`의 합계 주석 오류(60.4/25 → 60.0/40)를 정정하고
  `meta.yml:16-17`을 재기술 — 현재 파일은 정정 후 값(60.0/40, confidence high 근거 재확정)으로 존재.
  감사 시점 pNN 16건은 ingest로 확보되었으나 정정 당시 `pNN.png 0건`이었던 classify/merge/grade 3행은 감사 대상 아님(관측 기록).
- 판정: 통과

## B 전수 대조 (원칙 11-a) — N=M=items 정정 후 확정

- 명령: 표지(p01) 선언 판독 + 전사 문항 ID 목록화 + 배점 합산(정정 후 값으로 재검증)
- 출력:
  - N(표지 선언): 선택형 29 + 서술형 3 = 32문항, 총 15쪽
  - M(전사 ID): 선택형 1~29 연속 29건(결번·중복 0) + 서술형 블록 3건([서술형1]·[서술형2]·[서술형3]) = 32문항
  - `meta.yml: items` = 32 → N = M = items, missing=[] duplicate=[] extra=[]
  - 배점 합계(인쇄값 Fraction 정확합 — 260831 tier-3 arbiter BF7 확정):
    선택형 1.7+2.2+1.5+2.5+2.5+1.6+2.1+1.7+2.6+1.4+2.1+2.1+2.1+1.6+1.7+2.8+1.9+2.1+1.6+2.1+2.5+2.6+2.4+1.2+2.4+1.5+2.3+2.5+2.7 = 60.0점,
    서술형 7+6+15+12 = 40점, 합계 100점 — transcript:36 현재 `합 60.0점·서술형 합 40점` + verify corrected 행의
    `python -c Fraction 합산 n=29 sum=60` 재현 게이트로 검증됨. 정정 전 `60.4/25`는 원본 인쇄값이 아닌 집계 주석 계산 오류였음(extracted txt에 합계 인쇄 줄 없음).
  - 배점 표기 32건 `[n.n 점]` 정규식 확인 — verify "배점 표기 32건 확인"
- 판정: 통과 (정정 완료, 수정요청 0건 잔여)

## C 유형 정보 충실도 (원칙 13-a, 전 문항 이미지 대조 요건 충족)

- 명령: p02~p16 전수 대조 — verify transcribe 3~9행이 9개 블록(선택형 1~29+서술형 1~3) 축자 전사 증거
- 출력:
  - 발문 요구 행동 전부 일치 — verify 각 행 "지문 전문 + 문항 + <보기> + 서술형 조건을 축자 전사, 배점 인쇄값 보존"
  - Private Use 문자(··· 등) 변환 매핑값 그대로 보존 — 판독불가 아님으로 확인
  - <보기>·표(서술형3 「인물|성격|근거」 표)·밑줄 기호(㉠~㉤·ⓐ~ⓔ·Ⓐ) 전부 이미지와 동형
  - 고유 이미지 1건 해소: BIN0001(표지 로고, 939 bytes) — bindata 1/m=1, a=1 b=0, 판독불가 0건
  - EQED 0건 — verify "국어 과목 특성상 수식·좌표 객체 EQED 해당 0건 — 수식 손실 없음"
  - 서술형 조건 완전성: 서술형1-1(음보율 10자 이내 7점)·1-2(표현법 15자 이내 6점), 서술형2(반어 문장 ㊀+시련 상징 보조관념 2개 ㊁, 15점),
    서술형3(ⓐ·ⓑ 각 6점, 표 작성) — transcript와 이미지 정합
  - 관측 (차단 아님): 없음 (정정 전 자기모순은 260831 corrected로 해소됨)
- 판정: 통과 (BLOCKED 0건)

## D 누출·예외

- 명령: 전사본 내 `유형ID / Tier / TRAP / DF[0-9] / H6` grep + pNN 개수
- 출력: 전부 0건 (python grep `leaks:none`) · pNN 16건
- §2-a: 해당 없음 — 지문 전문(제망매가·속미인곡·춘향전·백석 수라·윤흥길·공선옥 등)은 학교가 제시한 **자극**으로 전문이 문항의 일부로 인쇄된 사실 그대로 전사됨.
  verify의 classify/merge/grade 3행(2026-08-31, pNN 0건 시절)은 감사 대상이 아니라 관측으로만 기록 — 감사자 수정 금지(원칙 8).
- 판정: 통과

## 판정

- **PASS** — N=32 M=32 missing=[] duplicate=[] extra=[] BLOCKED=[] 수정요청 0건(260831 정정 반영 완료)
- 다음: `type-proposer` 1차 분류 진입 가능 (arbiter 판정 후)
- 게이트 증빙: `grep -c '60\.4' meta.yml=0, grep -c '60\.0' meta.yml=1, grep -c corrected verify_log.tsv=1` — verify_log corrected 행에 기록
