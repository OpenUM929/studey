# 미분석 대상 재점검 — 261008
작성: 메인 루프(Codex/OMX), 작성자 현황 점검이며 독립 내용 감사 아님.

파일명 검색만으로 미분석을 단정하지 않고 verify_log·기존 합본 분석·카탈로그·WIP를 교차 확인했다. 범위는 transcript가 존재하는 등록 코퍼스63유닛이다. origin_data의 미등록 원천 전체 분석 여부까지 확정한 것은 아니다.

- 분류 원장 존재23유닛: 재분석 제외. 원장 존재는 품질·전수 완료·승인 증명이 아니다.
- 부교재3유닛: classify 행은 없지만 별도 분석/매핑·카탈로그 존재하여 미분석으로 취급하지 않는다. SUP-info 두 건은 info.md 전건 분류24/31 및 260908_03 매핑; SUP-math2는 260901_03 분류.
- 2024/2025 1학기24유닛: 레거시 카탈로그 근거는 있지만 새 규격 문항별 분석 완료를 확인하지 못했다. 완전 신규와 구분하여 '문항별 분석 결손 후보'다. 모두 지정 pNN 이미지0.
- 2학기 기말13유닛: 260902 임시 분류가 있으므로 무분석이라 부르지 않는다. 모두 pNN 이미지0; 정합성 감사 통과 후 보완할 대상. 기존 요청은 중복 발행하지 않는다.

**이번 시작 대상: EX-science-20241M.** 같은 과목의 이미 분석된 2학기 중간 두 시험을 다시 쓰는 작업은 철회한다. 이 유닛은 meta items28/pages7/render_dpi null, pNN0, bindata35. 페이지 이미지·감사 PASS가 없으므로 현재는 유형 분류 착수 불가. 재전사 대신 사람의 결손 보완 요청을 발행한다.

`analysis/refine/261008_EX-science-20241M_request.md` 참조. 정제 완료 후 시스템이 감사하고, 기존 카탈로그로 포착되지 않은 요구 행동·풀이 구조·관측 변형 축을 문항별로 분석한다. 소재·선지 형식만 달라진 경우 새 유형으로 과잉 분할하지 않는다. 확정 Tier 문제는 분류 가능성과 분리한다.

## 전수 목록
| corpus_id | classify 행 | pNN 수 | 상태 |
|---|---:|---:|---|
| EX-english-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-english-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-english-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-english-20242M | 32 | 13 | existing_classification_record |
| EX-english-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-english-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-english-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-english-20252M | 35 | 12 | existing_classification_record |
| EX-english-20261F | 31 | 10 | existing_classification_record |
| EX-english-20261M | 29 | 10 | existing_classification_record |
| EX-history-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-history-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-history-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-history-20242M | 1 | 8 | existing_classification_record |
| EX-history-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-history-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-history-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-history-20252M | 2 | 8 | existing_classification_record |
| EX-history-20261F | 1 | 8 | existing_classification_record |
| EX-history-20261M | 1 | 8 | existing_classification_record |
| EX-info-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-info-20252M | 1 | 4 | existing_classification_record |
| EX-korean-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-korean-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-korean-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-korean-20242M | 29 | 13 | existing_classification_record |
| EX-korean-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-korean-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-korean-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-korean-20252M | 2 | 16 | existing_classification_record |
| EX-math1-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-math1-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-math1-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-math1-20242M | 1 | 7 | existing_classification_record |
| EX-math1-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-math1-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-math1-20261F | 1 | 8 | existing_classification_record |
| EX-math1-20261M | 1 | 8 | existing_classification_record |
| EX-math2-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-math2-20252M | 2 | 7 | existing_classification_record |
| EX-science-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-science-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-science-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-science-20242M | 1 | 7 | existing_classification_record |
| EX-science-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-science-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-science-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-science-20252M | 2 | 8 | existing_classification_record |
| EX-science-20261F | 1 | 8 | existing_classification_record |
| EX-science-20261M | 1 | 8 | existing_classification_record |
| EX-social-20241F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-social-20241M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-social-20242F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-social-20242M | 1 | 9 | existing_classification_record |
| EX-social-20251F | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-social-20251M | 0 | 0 | legacy_catalog_evidence_no_item_analysis_confirmed |
| EX-social-20252F | 0 | 0 | provisional_analysis_refinement_pending |
| EX-social-20252M | 2 | 8 | existing_classification_record |
| EX-social-20261F | 1 | 10 | existing_classification_record |
| EX-social-20261M | 1 | 8 | existing_classification_record |
| SUP-info-2026-01 | 0 | 10 | existing_analysis_other_location |
| SUP-info-2026-02 | 0 | 5 | existing_analysis_other_location |
| SUP-math2-2026 | 0 | 18 | existing_analysis_other_location |
