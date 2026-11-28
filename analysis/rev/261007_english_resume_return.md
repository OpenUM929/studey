---
author: 메인 루프 (Codex/OMX = gpt-6-astra)
grade: proposal
reviewer: unset
date: 2026-10-07
---
# 영어 유형 분석 재개 반환

## 산출물과 범위
`output/261007/261007_05_catalog_update_EN.md` 및 연결된 4개 회차 분석안. 30+32+28+30=120문항 해부. 기존 유형 제안 배정119, 신규 후보/정본 배정 BLOCKED1(20261F 단답3). 기존형 패턴 확장도 확인 전 제안이다.
2026 두 회차 intake 감사는 `analysis/refine/261007_EX-english-20261{M,F}_intake_audit.md`; 실제 작성자는 메인 루프이며 독립 감사라고 표시하지 않는다.
원장 classify120행 및 후속 merge/grade/절차 보충12행 append. 이전 바이트 보존은 두 append_evidence JSON과 아래 검사로 확인했다. corpus 전사·meta·이미지, 정본 catalog/HARVEST_LOG/EXTRACTION_LOG, 보호 자는 수정하지 않았다.

## 재현 명령과 실측 결과
- `python -X utf8 output/261007/261007_english_author_selfcheck.py`: exit0. 원문에서 매번 기대 ID를 도출; expected/observed 전 목록 출력. 4회차 각각 missing/extra/duplicate/citation_errors/warnings=[]; 배점합 각100; TSV 8열 및 이전 바이트 prefix 해시 보존. 출력 `output/261007/261007_english_author_selfcheck.txt`. 작성자 보조 검사이며 보호 자·독립 수용 게이트의 대체가 아니다. 첫 실행의 2024 서답형 헤더 정규식 누락을 실제 헤더에 맞춰 수정한 후 재실행한 결과다.
- `git diff --check -- corpus/EX-english-20242M/verify_log.tsv corpus/EX-english-20252M/verify_log.tsv corpus/EX-english-20261M/verify_log.tsv corpus/EX-english-20261F/verify_log.tsv`: exit0. Git의 LF→CRLF 안내는 있으며 내용 오류는 없다.
- `python tools/check_assurance_contract.py`: exit1, **14 failures**. 기존 WIP 상태/NEXT11건 + 보호 자 게이트3건. 출력 `output/261007/261007_assurance_check.txt`. 보호 자와 다른 소유자의 WIP를 고쳐 통과시키지 않았다.
- 전체 `git diff --check`: exit2. 기존 `analysis/wip/solve-back-verifier_260912_info_ab50_policy_key.md:1593` EOF 공백 오류. 이번 작업 대상 밖이므로 보존했다.

## 판정 경계
구조 자기검증 통과와 저장소 전체 게이트 통과는 다르다. 전체 게이트는 ▲ blocked. 확정 Tier, T-09/신규 후보 재사용 축, 신규 ID 발급은 미확정. 학교 정답 대조나 독립 맹목 검증 완료도 주장하지 않는다.
다음은 REV_GUIDE §3-b의 사용자 확인 → 승인분만 조정자 반영이다. 분쟁만 별도 검토하며 일괄 독립 검토를 새 선행조건으로 요구하지 않는다. 정본 반영 전에는 EXTRACTION_LOG를 분석완료로 변경하지 않는다.
