# [정제 요청] 261008 — EX-social-20261M
작성: 메인 루프(Codex/OMX = gpt-6-astra), type-extractor 책임 지침 소비.
상태: HOLD — 정제 대기(사람). 기존 분류 16문항은 보존하며 재분류를 요청하지 않는다.

## 원본과 범위
- 1차 기출, 2026-1M 통합사회1 학생 응시본.
- 원본: `origin_data/EX-social-20261M/1학년1학기_통합사회1_중간.pdf`, 3,729,153 bytes, PyMuPDF 실측 8쪽.
- 표지 선언은 기존 전사 기준 선택형24 + 단답형3 = 27문항, 인쇄7쪽. 총점 ⚠️미확인.
- 기존 전사와 승인된 분석이 기록한 원본 스캔 결손이다. 같은 PDF를 확대·재렌더하는 작업을 반복하지 않는다. 로컬 파일명·경로 검색에서는 같은 회차의 다른 원본을 찾지 못했다.

## 보완 범위
- [ ] 미발견 선택형 6·8·16·18·21·23 및 단답형3: 잘리지 않은 문제지/원본 추가 확보. 현재 p02~p08에서 미발견으로 기록됨; 임의 페이지 대응 금지.
- [ ] 선택형2·4(p02),12(p04),14(p05): 잘린 자극·조건·선지까지 완결된 원본 확보.
- [ ] 이미 유형 배정된 5·7(p03),10(p04),22·24(p07),단답형1·2(p08)는 기존 배정을 보존하되 잘린 선지·표·조건을 보완. 이 7문항을 미분류 11문항과 중복 집계하지 않는다.

## 산출물과 금지
사람이 기존 자료를 보존하면서 `corpus/_images/EX-social-20261M/pNN.png`(전체면 dpi≥130), `corpus/EX-social-20261M/transcript.md`, `meta.yml`, `verify_log.tsv`에 보완 이력을 남긴다. 원본 교체 전 기존 자료·쪽 대응·출처를 보존한다. meta의 pages/items/transcribed_at/render_dpi/render_tool/confidence 및 method에 실제 작업을 기록한다. verify_log는 append-only, actor=refiner-human/refiner-ai, AI 사용 시 모델명 기록.
규격: corpus/_README.md §2-a·§2-b, docs/DATA_STANDARD.md §5.7·§5.7-A. 발문·식·조건·선지·공유자료·배점·그림 참조를 정확히 보존하고, 추측 전사·유형ID·변형축·함정·Tier 기입 금지. 도구는 사람이 tools/build_corpus_unit.py 등을 사용할 수 있다.
완료 신호: `정제 완료 EX-social-20261M`. 이후 바뀐 문항의 유형정보 및 전체 기대ID 대조를 감사하고, 통과한 미분류 문항만 분석한다.
