# 261014 재검증 리포트 — OCR 재확인 요청 대응 (7유닛 전수)

- 일자: 2026-10-14 · 실행: Codex/OMX 메인 루프 (solo, type-extractor lane)
- 계기: 사용자 "다시 ocr 확인 부탁할께" — 초판(261014) 정제물의 OCR fidelity 재점검
- 결론: **결함 2건 확정·시정, 전사본 7건 전면 교체, BLOCKED 109건 → 0건, 잔류 미확정 53건**

## 1. 확정된 결함 2건 (근거 포함)

### 결함 1 — 짝수면 180도 뒤집힘 ("90도 회전 보정" 기록은 오판)

- 증거: 저장 이미지 실물 판독(info p02·p04, math p04, english p02~p10, history p05·p07, science p05, korean2 p05·p11, korean1F p03·p05) + OCR 한글량 대조(뒤집기 전/후 2배 차이, 64면 전수 스크립트 `orient_detect.py`).
- 양상: 양면 스캔 뒷면(짝수면 p02·p04·…)이 180도 뒤집힌 채 저장됨. 홀수면은 정상. 영어면은 한글 지표가 부적합하여 실물 판독으로 확정.
- 시정: 짝수면 32장 PIL 180도 회전 저장(내용 무변형) → Windows OCR 재실행(`raw_ocr3`, 전 64면 행수 정상화) → vision 직접 판독으로 전사본 교체.
- 기존 `fix_and_render.py`의 landscape 회전 로직은 이번 PDF(전면 portrait)와 무관했으며, "90도" 서술은 사실이 아니므로 전사본·meta·원장에서 정정했다.

### 결함 2 — "학생 필기 미검출" 7건 전부 오판

- 증거: 바로잡은 이미지에서 필기구 풀이 흔적 확인 — 정보(선택지 표식·필산·답 기입), 수학(필산·덧그림), 영어(빨간펜 포함), 한국사·과학·국어2·국어1(선택지 표식·메모).
- 시정: variant 7건 전부 `master` → `student` 정정. 문면은 고사원안과 동일해 보이므로 ID는 유지. 필기는 문면과 분리 기록(전사본 `[필기:]` 행).
- 참고: DATA_STANDARD §4 variant 정의(master=고사원안 | student=학생 응시본)에 따른 정정이다.

## 2. 유닛별 재검증 결과

| 코퍼스ID | 뒤집기 시정 | 전사 수단 | 결과 | 감사 |
|---|---|---|---|---|
| EX-info-20262M | p02·p04(+p06) | vision 전면 | 전수 25, 미확정 1(5번 역슬래시 바이트) | PASS(미확정 1) |
| EX-history-20262M | p02·p04·p06·p08 | vision p03·p05·p07 + OCR | 전수 31, 미확정 11 | PASS(미확정 11) |
| EX-science-20262M | p02·p04·p06·p08 | vision p03·p04·p05 + OCR | 전수 28, 미확정 10 | PASS(미확정 10) |
| EX-math2-20262M | p02·p04·p06·p08 | vision 전면 | 전수 23, 미확정 0 | PASS(미확정 0) |
| EX-korean-20262M | 짝수 6장 | vision p05·p11 + OCR | 전수 36, 미확정 12 | PASS(미확정 12) |
| EX-english-20262M | p02·p04·p06·p08·p10 | vision 홀수면·p10 + OCR ko·en | 전수 28, 미확정 4 | PASS(미확정 4) |
| EX-korean-20261F | 짝수 6장 | vision p03·p05 + OCR | 전수 36, 미확정 14 | PASS(미확정 14) |

- 초판 감사 7건(PASS(BLOCKED n))은 효력 상실(원문 보존). r2 감사 7건(`analysis/refine/261014_*_intake_audit_r2.md`)이 현행.
- 잔류 미확정 53건은 귀속 확정·구조 확보 상태의 세부 표기 미확정(OCR 파편·한자·기호)으로, 이미지 대조 후 해제 가능. S3 분모에서 제외하며 미출제로 읽지 않는다.
- 영어 표지 선언 "서술형 6문항" vs 실제 서술형 지시문 8건 불일치는 인쇄 특성으로 전사본에 기록했다.
- 국어1 파일명-표지 충돌(중간 vs 기말)은 표지 선언 채택(2026-1F) 유지.

## 3. 변경 파일 목록 (기존 원장 무수정)

- 교체: `corpus/EX-*/transcript.md` 7건, `corpus/EX-*/meta.yml` 7건(variant student·scope full·render_rotation 180)
- 바로잡기: `corpus/_images/EX-*/pNN.png` 짝수면 32장(180도 회전)
- 추가(append-only): `corpus/EX-*/verify_log.tsv` 재검증 행, `analysis/EXTRACTION_LOG.md` #73~79
- 신규: `analysis/refine/261014_*_intake_audit_r2.md` 7건, `analysis/refine/261013_intake_checkpoint.md` 재검증 절
- 증거: `Temp/opencode/raw_ocr3/` (뒤집기 후 OCR 64면), `raw_ocr3en/EX-english-20262M/` (en-US OCR 10면)
- 초판 리포트(`output/261014/261014_01_intake_report.md`)는 기록으로 보존한다.

## 4. 기계 게이트

- `gate_check.py` 7/7 PASS (이미지 수·유효성, 전사본 이미지 링크·무누출 선언, 원장 컬럼, 메타 6필드, 감사·원본 존재).

## 5. 남은 일 (이번 범위 밖)

1. 잔류 미확정 53건: 원본 대조(사람) 후 해제 — 특히 정보 5번 역슬래시 바이트, 서답형 가림박스 표기 7건(역사), 단답형6 정책논제(국어1).
2. 분류(PROPOSE): 미확정 세부를 S3 분모에서 제외하고 진입 가능.
3. C: 여유 1.5GB — `msys-src` 클론·`raw_ocr`旧·`raw_ocr2` 정리 여부 결정 필요.
