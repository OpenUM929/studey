# [정제 요청] 261008 — EX-science-20241M
담당: 메인 루프, type-extractor 책임 지침 소비. 상태: HOLD — 정제 대기(사람).

## 범위·실측
- 자료 등급1차 기출, 2024학년도1학기 중간 통합과학.
- 원본: `origin_data/2024_1학기_1학년_중간/2024_1학기_중간_1학년_통합과학_고사원안.hwp` 2,725,888 bytes.
- 기존 `corpus/EX-science-20241M/transcript.md`, `meta.yml`, `verify_log.tsv` 보존. meta pages7/items28, render_dpi null. 원본 표지 선언 수·총점은 페이지 이미지 부재로 ⚠️미확인. meta 값을 원본 실측으로 포장하지 않는다.
- `corpus/_images/EX-science-20241M/`의 pNN.png=0; bindata35는 삽입 그림이며 페이지 전체를 대신하지 않는다.

## 필요한 보완(기존 정제물을 무조건 재전사하지 않음)
- [ ] 사람이 원본 HWP를 PDF화하고 전체 면을 p01.png…pNN.png로 제공(dpi≥130, 권장160). 표지 포함 물리면 수·인쇄 본문면 수 별기.
- [ ] 기존 transcript와 페이지를 대조하여 발문·수식 구조·조건·선지·공유자료·배점·그림 참조의 결손만 보완. 추측 금지, 미판독 기록.
- [ ] meta의 pages/items 및 transcribed_at/render_dpi/render_tool/confidence를 실제 작업 기록으로 채움.
- [ ] verify_log에 실제 수행한 transcribe/unreadable 행만 append(actor refiner-human 또는 refiner-ai, 사용 모델·도구 reason 기록). 기존 행 삭제·변경 금지.

규격: corpus/_README.md §2·§2-a·§2-b, docs/DATA_STANDARD.md §5.7·§5.7-A. 산출물은 기존 corpus 유닛과 해당 _images 폴더만. 유형ID·변형축·함정·Tier 기입 금지. 인용 산문은 이미지 링크 규칙 적용. 개별 숫자는 원문 그대로, 유형 정보를 추측하여 복원하지 않음.
사람이 사용할 수 있는 도구: tools/build_corpus_unit.py, tools/hwp2md.py, tools/render_hwp_pages.py. 시스템 AI는 정제를 대신 실행하지 않는다.
완료 신호: 「정제 완료 EX-science-20241M」. 이후 전체28이라는 meta값을 맹신하지 않고 원본 기대ID·전사ID·배점·유형정보·누출을 검사해 PASS 후 유형 분석한다.

## 261008 원천 직접 확인에 따른 추가 보완 요청
원본 선언28문항 및 원본 BinData35/35 일치 확인. 다만 기존 hwp5html 변환은 EqEdit85개를 누락한다. 동일 변환 재실행만으로는 해결되지 않는다.
- [ ] 선택형1(1개),8(12개),9(13개),10(21개),11(17개),12(9개),서술형2(10개),서술형4(2개): 원본 수식 개체의 기호·관계식·화학식·전하·단위를 원본 지면과 맞춰 보완.
- [ ] 선택형14의 분수·표 배치를 원본과 대조. 분자/분모를 일렬 텍스트에서 추측하지 않음.
- [ ] 기존 문항 순서·그림35개는 보존. 기존 hwp5html만 다시 돌리는 보완은 수식 손실이 반복되므로 불충분.
상세 근거: analysis/refine/261008_EX-science-20241M_source_audit.md. 이 추가 요청은 전사 완료/PASS가 아니다. HOLD — 정제 대기(사람).

