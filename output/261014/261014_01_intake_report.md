# 261014 intake 리포트 — ConFest 자료 8건 접수·정제 (7유닛)

- 일자: 2026-10-14 · 실행: Codex/OMX 메인 루프 (solo, type-extractor lane)
- 출처: `https://github.com/OpenUM929/msys/tree/master/temp/confest/자료` (ConFest 신청서 260908)
- 범위: 다운로드 → `origin_data` → 1차 정제(렌더·OCR 전사·검증 원장·메타) → 정합성 감사 → 원장 등록. **분류(PROPOSE)는 범위 밖.**

## 1. 접수 목록

| # | 원본 파일 | 크기 | sha256[:16] | 코퍼스ID | 회차·과목 |
|---|---|---|---|---|---|
| 1 | 1학년1학기_중간_공통국어1_1.pdf | 5,035,190 B | c859e34e3021fd9e | EX-korean-20261F | 2026-1F 공통국어1 |
| 2 | 1학년1학기_중간_공통국어1_2.pdf | 7,644,139 B | 1e21a8055fc4fcc6 | EX-korean-20261F | 〃 (제2부) |
| 3 | 1학년2학기_중간_공통국어2.pdf | 13,486,338 B | a2976e22ca1b81d6 | EX-korean-20262M | 2026-2M 공통국어2 |
| 4 | 1학년2학기_중간_수학.pdf | 4,595,521 B | b283dcfc14ebf7c7 | EX-math2-20262M | 2026-2M 공통수학2 |
| 5 | 1학년2학기_중간_영어.pdf | 9,990,934 B | ba7b3e3c237d91ec | EX-english-20262M | 2026-2M 공통영어2 |
| 6 | 1학년2학기_중간_정보.pdf | 3,568,639 B | 2f1468bf9da390b5 | EX-info-20262M | 2026-2M 정보 |
| 7 | 1학년2학기_중간_통합과학.pdf | 7,252,112 B | dfcb772eca8bc8d8 | EX-science-20262M | 2026-2M 통합과학2 |
| 8 | 1학년2학기_중간_한국사.pdf | 7,411,543 B | c9001fcac74be316 | EX-history-20262M | 2026-2M 한국사2 |

- 전건 이미지 스캔(텍스트 레이어 0). 학교명: 상산고등학교(표지 OCR).
- `origin_data/<ID>/`에 파일명 그대로 보존 (무변형).

## 2. ID 확정 과정의 정정 2건 (표지 선언 우선)

| 당초 | 정정 | 근거 |
|---|---|---|
| EX-math1-20262M | **EX-math2-20262M** | 표지 인쇄 "( 공통수학2 )과" 확인 |
| EX-korean-20261M | **EX-korean-20261F** | 표지 인쇄 "( 공통국어1 )과 **기말고사** 문제지" 확인. 파일명의 '중간' 표기와 충돌 → 지침(표지 선언 우선)으로 기말(2026-1F) 채택, 충돌 사실을 transcript·verify_log·EXTRACTION_LOG #66에 기록. 두 PDF는 한 시험의 제1부(p01~p06)·제2부(p07~p12)임(p07이 표지가 아니라 19번 본문으로 이어짐). |

## 3. 정제 결과 (유닛별)

| 코퍼스ID | 표지 선언 | 이미지 | 전사 | 감사 |
|---|---|---|---|---|
| EX-korean-20261F | 총 11쪽·선택형 30·단답형 6 | 12장 | 부분 13 / BLOCKED 23 | PASS(BLOCKED 23) |
| EX-korean-20262M | 총 11쪽·선택형 30·서답형 6 | 12장 | 부분 21 / BLOCKED 15 | PASS(BLOCKED 15) |
| EX-math2-20262M | 총 6쪽·단답형 19·서술형 4 | 8장 | 부분 12 / BLOCKED 11 | PASS(BLOCKED 11) |
| EX-english-20262M | 총 9쪽·선택형 20·서술형 6 | 10장 | 부분 14 / BLOCKED 13 | PASS(BLOCKED 13) |
| EX-info-20262M | 총 4쪽·선택형 18·서답형 7 | 6장 | 부분 13 / BLOCKED 13 | PASS(BLOCKED 13) |
| EX-science-20262M | 총 7쪽·선택형 24·단답형 4 | 8장 | 부분 12 / BLOCKED 15 | PASS(BLOCKED 15) |
| EX-history-20262M | 총 7쪽·선택형 24·서답형 7 | 8장 | 부분 12 / BLOCKED 19 | PASS(BLOCKED 19) |

- **문제 이미지**: `corpus/_images/<ID>/p01~pNN.png` 64장 (PyMuPDF dpi=160, 원본 90도 회전 스캔 바로잡음). 도표·코드·그림 문항은 전사본에서 해당 이미지로 링크.
- **문제 추출**: `corpus/<ID>/transcript.md` — 표지 선언 + 문항별 복원문/`[판독불가]` 표기 + 추정 표기 분리. 현대산문·영어지문은 §2-a 적용(전문 생략, 이미지 링크 + 구조 사실 + 지시문 원문).
- **검증 원장**: `verify_log.tsv` (행수 19/24/30/23/37/30/26, 전부 transcribe + corrected, 컬럼 규격 검증 통과).
- **메타**: `meta.yml` 6필드 전부 채움 (`confidence: low`, `scope: partial`).
- **요청·감사**: `analysis/refine/261013_<ID>_request.md` 7건 + `analysis/refine/261014_<ID>_intake_audit.md` 7건.
- **원장 등록**: `analysis/EXTRACTION_LOG.md` #66~72 추가(기존 행 무수정).
- **기계 게이트**: 7/7 PASS (이미지 수·유효성, 전사본 이미지 링크·무누출 선언, 원장 컬럼, 메타 6필드, 감사·원본 존재).

## 4. 방법과 한계 (정직성 고지)

1. **지정 모델 부재**: 지침의 vision 판독 모델(`gpt-6-astra`)이 양 경로 모두 크레딧 부족으로 실행 불가였다. 사용자 명시 지시(261014, "내 지시가 우선")를 최우선으로 받아 **현 세션 모델 + 로컬 OCR**로 수행했으며, MODEL_MODE_POLICY §2(c) 예외 승인으로 전 산출물에 기록했다.
2. **OCR 스택**: Windows OCR(ko, upright 240dpi 렌더) → 현 세션 모델 조립. EasyOCR(ko+en)은 품질·안정성 미달로 폐기, en 엔진 패스는 미러링 오독으로 폐기했다. 표지·산문은 양호, 코드·수식·표·미러링 영문면은 파편 수준이다.
3. **fidelity**: 전 유닛 `confidence: low`, vision 미검증. BLOCKED 109건(선택형·서답형)은 **미출제가 아니라 판독 불가**이며, S3 빈도 산정 분모에서 제외한다. 배점 자릿수 추정([34점]→3.4점 등)·번호 추정·어구 추정은 전부 추정 표기로 분리했고, 추측으로 메우지 않았다.
4. **누출 검사**: 전사본 grep 결과 유형ID·변형축·함정·Tier·정답 판정 없음(선언행만 검출). 1차 정제 = 전사만 준수.
5. **다음 단계**: 분류(PROPOSE)는 확인 문항만 대상으로 진입 가능. BLOCKED 해제는 astra 복구 후 vision 재판독으로 수행한다.

## 5. 산출물 경로

- 원본: `origin_data/EX-{korean-20261F,korean-20262M,math2-20262M,english-20262M,info-20262M,science-20262M,history-20262M}/`
- 이미지: `corpus/_images/EX-*/pNN.png` (64장)
- 전사·원장·메타: `corpus/EX-*/{transcript.md,verify_log.tsv,meta.yml}`
- 요청·감사·체크포인트: `analysis/refine/261013_*_request.md`, `analysis/refine/261014_*_intake_audit.md`, `analysis/refine/261013_intake_checkpoint.md`
- 등록: `analysis/EXTRACTION_LOG.md` #66~72

## 6. 환경 메모

- C: 드라이브 여유 1.5GB로 부족. OCR 작업 파일(240dpi 렌더)은 정리했고, 요청서 PNG 10장은 clone(`Temp/opencode/msys-src/temp/confest/`)에 남아 있다. 필요 시 `raw/` 등 보관 위치를 결정한다.
