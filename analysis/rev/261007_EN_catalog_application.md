---
author: 메인 루프 (Codex/OMX = gpt-6-astra)
reviewer: unset
grade: application-record
date: 2026-10-07
scope: English 4 corpus units
---
# 영어 유형 정본 반영 기록

## 실제 수행
사용자가 후속 수행을 반복 지시하고 불필요한 재승인 정지를 명시적으로 지적했다. 메인 루프는 형식적 선택 질문을 철회하고 원문에 근거한 비보호 카탈로그 후속 반영을 수행했다. 이는 새 독립 판정이나 보호 자 변경 승인을 만들어 낸 것이 아니다. 실행 모델은 런타임 turn_context의 gpt-6-astra/low로 확인했다.

- 기존형106문항 빈도 반영 후 ID 대조.
- 경계13문항의 실제 발문·조건 재대조 후 관측 하위형으로 추가 기록. 문법필수 조건은 유지하고 제시어 추가 금지/허용을 문항별로 구분. 형태·요약·단어 추출 등 출력 차이를 지우지 않았다.
- 누적119문항 기록. EX-english-20261F 단답형3은 교정어 생성 신규 후보로 남기고 임의 ID 또는 W-02 강제 배정을 하지 않았다.
- 카탈로그의 과거 문구·빈도는 보존하고 날짜별 후속 주석과 119개 출처행을 추가했다. 최초 부분반영14개 미결 목록은 역사이며 후속 절이 현재 미결1개를 명시한다.
- HARVEST_LOG 8행(첫 적용4+후속4), 각 corpus verify_log 실반영119행, REV_LOG2행을 추가했다. 기존 바이트 보존 검사 통과.
- EXTRACTION_LOG 20242M/20252M/20261M은 전수 유형 기록 후 분석완료, 20261F는 후보1 미반영이므로 추출완료 유지. TYPE_CATALOG 현황도 119/120으로 동기화했다.

## 변경 파일
analysis/catalog/english.md · analysis/TYPE_CATALOG.md · analysis/EXTRACTION_LOG.md · analysis/REV_LOG.md · corpus/HARVEST_LOG.tsv · 영어4개 corpus verify_log.tsv. 생성문항·원전사·meta·이미지·보호 자·타 소유 WIP는 변경하지 않았다. 커밋하지 않았다.

## 검증
- `python -X utf8 output/261007/261007_english_author_selfcheck.py`: exit0; 원문 기대120=관측120, ID 누락/중복/추가/인용구조 오류0, 배점 각100. 독립 내용검증 아님.
- 정본 출처표119개를 처분표와 corpus+문항ID로 대조: missing/extra/duplicate/citation_mismatch=[]; 후보1은 별도 유지. 전 목록 `output/261007/261007_EN_catalog_application_validation.json`, 현 상태120행 `output/261007/261007_08_EN_application_result.tsv`.
- `python tools/build_catalog_index.py --check`: exit0, 157 rows 일치. 새 유형 ID 없음.
- `python tools/textpatch.py --self-test`: seeded=10, undetected=0. 실패/경고 문구는 의도된 mixed-ending fixture 출력이며 실제 편집 파일의 경고가 아니다.
- 대상 `git diff --check`: 처음 자체 추가 절의 EOF 공백1건을 발견하여 수정하고 재검증했다. Git LF→CRLF 안내는 별도이다.
- `python tools/check_assurance_contract.py`: exit1, 기존14 failures 유지(WIP11+보호 자3). 전체 저장소 PASS라고 하지 않는다. 출력 `output/261007/261007_EN_post_application_assurance.txt`.

## 남은 제한
신규후보1의 추가 관측, 일부 하위형 재사용축2개, 확정 Tier, 2026 전년 동회차 완결 비교 및 학교 답 허용범위는 미해결이다. 이들은 이미 확인한 실제 관측 빈도 기록을 취소하거나 다시 일괄 승인 질문으로 돌릴 사유가 아니다. 다른23개 과목 산출물을 전수 검토했다는 주장도 하지 않는다.
