# 261013 intake checkpoint — HOLD (resource exhausted)

- 상태: ~~`HOLD — resource exhausted`~~ → **완료 (261014, 사용자 명시 지시로 현 세션 모델 + 로컬 OCR 경로)**.
  opencode 경로: "Insufficient account funds" · openai 경로: "credit_balance_exhausted" (261013 재확인).
- 사용자 결정 변경 (261014): **현재 모델로 진행** (사용자 명시 지시 최우선) — MODEL_MODE_POLICY §2(c) 예외 승인으로 기록. EasyOCR·Tesseract 대신 Windows OCR(ko, ko+en 아님) + 현 세션 모델 조립으로 전사.

## 완료 단위 (7유닛, 전부 = E1 접수·E2 렌더·E3 요청서)

| 코퍼스ID | 회차 | 과목 | 원본(origin_data/) | 쪽수 | 렌더 sha256[:16] |
|---|---|---|---|---|---|
| EX-korean-20261M | 2026-1M | 국어 | 1학년1학기_중간_공통국어1_1.pdf(6p) · _1_2.pdf(6p) | 12 | c859e34e3021fd9e · 1e21a8055fc4fcc6 |
| EX-korean-20262M | 2026-2M | 국어 | 1학년2학기_중간_공통국어2.pdf | 12 | a2976e22ca1b81d6 |
| EX-math1-20262M | 2026-2M | 수학 | 1학년2학기_중간_수학.pdf | 8 | b283dcfc14ebf7c7 |
| EX-english-20262M | 2026-2M | 영어 | 1학년2학기_중간_영어.pdf | 10 | ba7b3e3c237d91ec |
| EX-info-20262M | 2026-2M | 정보 | 1학년2학기_중간_정보.pdf | 6 | 2f1468bf9da390b5 |
| EX-science-20262M | 2026-2M | 통합과학 | 1학년2학기_중간_통합과학.pdf | 8 | dfcb772eca8bc8d8 |
| EX-history-20262M | 2026-2M | 한국사 | 1학년2학기_중간_한국사.pdf | 8 | c9001fcac74be316 |

- 산출 완료물:
  - `origin_data/<ID>/<원본 PDF>` 8건 (원본 훼손 없음, 파일명 보존)
  - `corpus/_images/<ID>/p01~pNN.png` **64장** — PyMuPDF dpi=160 (지침 §1·§2 렌더 완료)
  - `analysis/refine/261013_<ID>_request.md` **7건** — 정제 요청서 (type-extractor 발행, §4 규격)

## 완료 단위 추가 (261014 — 정제물 4종 + 감사 + 원장)

- 7유닛 전부: `corpus/<ID>/transcript.md` · `verify_log.tsv` · `meta.yml`(6필드, confidence low, scope partial) · `analysis/refine/261014_<ID>_intake_audit.md`(전부 PASS(BLOCKED n)) + `analysis/EXTRACTION_LOG.md` #66~72행 추가.
- ID 정정 2건: EX-math1-20262M→EX-math2-20262M (표지 '공통수학2'), EX-korean-20261M→EX-korean-20261F (표지 '기말고사', 파일명 '중간'과 충돌 — 표지 선언 채택).
- 문제 이미지: `corpus/_images/<ID>/pNN.png` 64장 (upright 회전 보정, dpi160) — 보관 완료. 도표·코드·그림 문항은 transcript에서 이미지 링크.
- 정직성 고지: vision 미검증 — BLOCKED 문항(n=13/19/15/11/15/13/23)은 미출제가 아니며 S3 분모에서 제외. 분류(PROPOSE) 진입 시 BLOCKED 제외.

## 미완 단위 (없음 — 아래는 후속 단계, 이번 범위 아님)

전 유닛 공통: `corpus/<ID>/transcript.md` · `corpus/<ID>/verify_log.tsv`(transcribe 행) · `corpus/<ID>/meta.yml`(6필드) · `analysis/refine/261013_<ID>_intake_audit.md`(S2 감사, PASS/PASS(BLOCKED n)/반려) + `analysis/EXTRACTION_LOG.md` 신규 7행.

## 재개 명령 (다음 세션 시작점)

1. gpt-6-astra 크레딧 복구 확인 — subagent 1회 vision probe 성공 시 진행 (실패 시 여전히 `HOLD`, 폴링 금지).
2. **파일럿 1유닛**: EX-info-20262M (6p) — vision 판독 전사 → transcript.md 초안 → 포맷 준수 감사 후 다음 유닛 파동 발주 (staged dispatch).
3. 나머지 유닛 (질서대로): EX-history → EX-science → EX-math1 → EX-korean-20262M → EX-english-20262M → EX-korean-20261M(2파트, 12p).
4. 전사 완료 후: 요청서 내 규격(corpus/_README.md 게이트·§2-a P-지문·§2-b 유형 우선, DATA_STANDARD §5.7·§5.7-A) 준수 점검 → verify_log·meta.yml 작성 → intake 감사 → EXTRACTION_LOG 행 추가.

## 전사 규격 요약 (지침 핵심)

- 축자 전사 · 유형 정보 정확(발문 요구 행동·수식 구조·조건박스·선택지 구조·배점대·자료 공유) · 도표 문항은 `![](../_images/<ID>/pNN.png)` 링크 필수
- §2-a: 인용 연속 산문 지문(영어·국어 독해)은 전문 재생산 금지 → 이미지 링크+구조 사실(단락 수·어휘 수·첫/끝 5어·빈칸 위치·지시문 원문). 학교 문면은 항상 축자.
- 금지: 유형ID·변형축·함정·Tier 기재, 값 추측. 판독 불가는 unreadable 행, 13-c 예외 수치만 유형 정보로 승격.
- verify_log actor=`refiner-ai`(reason에 모델명) / `refiner-human` · meta.yml `method`에 도구·모델명.
- 분류(PROPOSE)는 본 정제 게이트 PASS 후에만 — 이번 범위 아님.

## 관측 메모

- PDF 8건 전부 텍스트 레이어 0 (이미지 스캔). 읽힌 페이지 수 = 위 표.
- ConFest 신청서 스크린샷 10장은 자료 폴더 밖(부모 dir)에 있어 origin_data에 미포함 — 필요 시 `raw/` 등 결정.
- 공통국어1_1/_1_2가 한 시험의 두 파트인지는 표지 판독으로 확정 (하나의 유닛으로 등록, 필요 시 -01/-02 분리 검토).

## 재검증 완료 (261014 — OCR 재확인 요청 대응)

- 사용자 요청 "다시 ocr 확인"에 따라 전수 재검증. 결함 2건 확정·시정:
  1. **방향 오판**: 짝수면(양면 스캔 뒷면) 180도 뒤집힘을 "90도 회전"으로 잘못 기록. 32장(PIL 180도 회전 저장, 내용 무변형)을 바로잡고 Windows OCR 재실행(raw_ocr3, 전 64면) + vision 직접 판독으로 전사본 7건 전면 교체.
  2. **필기 오판**: "학생 필기 미검출" 7건 전부 오판. 바로잡은 이미지에서 필기구 풀이 흔적 확인 → variant 7건 전부 master에서 student로 정정(ID 유지, 문면 동일).
- 초판 감사(261014, PASS(BLOCKED n)) 7건은 효력 상실(원문 보존). r2 감사(261014_*_intake_audit_r2.md) 7건이 현행: 전부 PASS(미확정 n), BLOCKED 0.
- 결과: 선택형/단답형/서술형 전수 귀속 확정. 잔류 미확정 53건(정보 1·역사 11·과학 10·수학 0·국어2 12·영어 4·국어1 14)은 이미지 대조 요망 세부이며 S3 분모에서 제외.
- 원장: EXTRACTION_LOG #73~79 추가(기존 #66~72 무수정). verify_log 7건 append-only 추가. meta 7건 갱신(variant student·scope full·render_rotation 180).
- 산출물: output/261014/261014_01_intake_report.md는 초판 기록으로 보존하고, 본 재검증 리포트를 output/261014/261014_02_reverify_report.md로 발행.
