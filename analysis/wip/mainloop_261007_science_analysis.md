---
actor: mainloop
author: 메인 루프 (Codex/OMX = gpt-6-astra)
model_mode: astra-only
task: science_analysis
target: EX-science-20242M / EX-science-20252M
status: in-progress
updated: 2026-10-07
---
# 통합과학 유형 분석
사용자 다음 과목 지시. 백로그 국어 다음 통합과학. Astra intake 두 유닛 PASS(2025 배점 인덱스 정정 요청 유지). 29+29문항, 이미지7+8면. solo 직접 수행; 예산 미측정으로 발주 없음. 이전 Opus 안은 역사 입력이며 게이트 아님.
| no | 범위 | state | 산출물 |
|---|---|---|---|
| 1 | 20242M 29문항 | in-progress | output/261007/261007_12_type_analysis_EX-science-20242M.md |
| 2 | 20252M 29문항 | pending | output/261007/261007_13_type_analysis_EX-science-20252M.md |
| 3 | 통합·전수 검증 | pending | output/261007/261007_14_catalog_update_SC.md |
허용: 전사·이미지 읽기, proposal·자기 WIP, 실제 분류 원장 append. 금지: 정제·보호 자·기존 역사·남의 WIP 수정. Tier 미결 분리.
전환: 사용자 미분석만 진행 지시(261008). 기존20242M/20252M 재분석 계획 철회, 산출12~14 미작성. 새 실측 output/261008/261008_01_analysis_inventory.md.
HOLD — 정제 대기(사람): EX-science-20241M pNN0/render_dpi null, 결손 보완 요청 발행.
전환 근거(261008): 사용자가 미완료 분류 계속 지시. 과학의 정제 미완을 재확인하고 독립 잔여인 사회2026-1M을 점검했으나 11문항 원본 결손 지속. 기존 Astra·Opus 분류 수용, 중복 분류 금지. 결과: output/261008/261008_02_remaining_classification.md.
261008 원천 대조 완료: 선택형24+서술형4 존재, 수식85개 변환 누락(8문항), BinData35/35일치. 상세 analysis/refine/261008_EX-science-20241M_source_audit.md. 신규 분류0; 사람 정제 보완 요청에 결손 위치 추가.
261008 사용자 직접 수행 우선 지시 적용: 과학20241M 원본8면·수식85개 복원 완료,28/28문항별 분석(기존27+허블후보1),ID차이·중복·인용경고0,배점100. 보고서 output/261008/261008_05_type_analysis_EX-science-20241M.md. 독립 검토·확정Tier 미실시.
NEXT: 같은 과학 미완료 EX-science-20241F 원천/기존 분석 중복 확인 후 원본 페이지 확보·문항별 분류. 사회11문항은 원본 자체 절단으로 별도 보류. 사용자 직접 원천 확인·수행 지시 범위에서 재승인 질문 없이 진행.
261008 이어쓰기 실측: EX-science-20241F 31ID(24+7), 배점100, 페이지0, 원본 수식32개 누락(9문항 위치 확인). 정합성 RETURN; analysis/refine/261008_EX-science-20241F_intake_audit.md. 최신 사용자 AGENTS 사람 정제 경계를 우선하여 corpus 미수정.
NEXT: EX-science-20241F 페이지·수식 보완 반환 시 변경부+전수 이미지 정합성 감사 후31문항 분석. 보완 전에는 미완료 후보 중 intake PASS 자료만 찾아 진행; 기존 수용 분석 중복 금지.
261008 분기 근거: 미분류 후보는 정제 결손; 별개로 사용자 수용 기존 한국사 분석의 미반영(261006_09)을 확인하여 append-only 적용을 먼저 수행. 타 소유 WIP는 읽기만 한다.
261008 한국사 history.md 기존7유형 보강+후보5 append 완료. F-06 변경 없음. 원문 prefix 보존. NEXT: 인덱스 검사 및 한국사 반영 추적 기록, 원 제안 귀속 충돌은 보류 유지.
261008 후속 완료: 한국사 원장4건·귀속 정정, 과학MC05 회차 정정。등록63, 페이지없는36; 신규 분석 가능 PASS유닛 미확인. 근거 output/261008/261008_07_remaining_readiness.md.
NEXT: EX-science-20241F 정제 요청 발행 후 사람 정제 반환을 감사. 신규 ID·확정Tier 미결 분리.
261008 정제 요청 발행 완료: analysis/refine/261008_EX-science-20241F_request.md. 현재 신규 분석 분기 HOLD — 정제 대기(사람). NEXT: 해당 반환물 변경분 확인→31문항 정합성 감사→PASS 후 분류. 완료된 한국사 반영·과학20241M 재수행 금지.
261008 실제 원천 작업: 감사용 scratch 9면 렌더링·전 페이지 시각 대조 완료. 물리9=표지1+본문8;31문항 확인. native_page_audit.json 저장. corpus 수정·신규분류 없음.
NEXT: 최신 AGENTS 사람 정제 제한과 앞선 직접 정제 예외의 충돌 해소 후 32수식 보완 및31ID 감사→유형 분석. scratch 렌더링 반복 금지.
261008 사용자 미완료 직접 정제 승인 적용 완료. EX-science-20241F 원본9면/수식32 보완;31ID 전수·100점 author-selfcheck PASS.
NEXT: EX-science-20241F 31문항 proposal 유형 분석. 완료 정제 반복 금지. 독립 감사·확정Tier와 구분.
261008 EX-science-20241F 31문항 author-proposal 완료: 기존30+후보1; expected/observed31, missing/extra/duplicate/citation warning0,100점. verify_science_20241F.py exit0. classify31행 순차 append. GT05·BI06·MC03 하위구조를 분리 설명; 독립감사·확정Tier 미실시.
NEXT: EX-science-20251M 기존 분석 중복 확인→미완료 정제만 보완→전수 유형 분석. 미결 후보/정답해석은 별도 보류하고 다음 유닛 계속.
261008 EX-science-20251M 32문항 author-proposal 완료: 기존31+후보1,ID차이/중복/인용경고0,100점,검증exit0. 원본PDF10면/HWP수식107 보완, classify32행 append. 서술8 용수철 이상조건 충돌은 분리보류; 분석 누락 아님.
NEXT: EX-science-20251F 원천 PDF/HWP·기존분석 중복 확인→필요 정제 보완→전수 분류. 20241F·20251M 완료분 반복 금지.
261008 EX-science-20251F 29문항 author-proposal 완료: 기존27+후보2, expected/observed29, 누락/추가/중복/인용경고0,100점; verify_science_20251F.py exit0. classify29행 append. 독립감사·확정Tier 미실행.
NEXT: EX-science-20242F 기존 임시분석·정제 반환 상태 확인 후 가능한 분석 진행. 완료된 2024/2025 1학기 과학4유닛 재분석 금지.
261008 사용자 재명시: 이번 미완료 작업은 직접 정제·분류 우선지시 적용, 동일 권한 재질문 금지. EX-science-20242F 원본8면·92수식 보완,32ID 분석/100점 검증. 선택12 공식복수정답,단답8 순환명 충돌은 원문문제로 분리. 선택18 도식·선지대조로 유보해소.
NEXT: EX-science-20252F 원본·기존 임시분석 확인→미완료 정제 직접보완→전수 유형분석. 완료한32문항 재분석 금지.
261008 EX-science-20252F 33ID/8면/75수식/100점 분석완료. ID차이·중복·인용경고0,검산농도4/5·분취2/13·효율40kJ 확인. classify33행append. 정식ID·독립감사·Tier는별도.
NEXT: 과학 미완료분 처리 후 EX-info-20252F 원본·임시보고서 확인→미완료정제 보완→문항별유형분석. 과학완료분 중복분석 금지.
261008 EX-info-20252F 25ID/100점 분석완료,22코드 실행·3개념 대조,기존13+후보12,인용경고0. classify25행append.
NEXT: EX-history-20241M 29문항 원본대조·미완료정제보완·유형분석. 한국사 기존수용2학기/2026분석 재작업금지.
261008 EX-history-20241M 29ID/7면/100점 proposal 완료. 기존28+기존후보1,ID차이·중복·인용경고0. 선택22 설명근거/서술공식키 미결 분리. classify29행append.
NEXT: EX-history-20251M 원본29문항 대조→필요정제만 보완→유형분류·20241M동일회차 비교. 기존수용2학기/2026분석 반복금지.
261008 EX-history-20251M 29ID/9면/100점 proposal 완료. 기존21+기존후보8,ID차이·중복·인용경고0. 2024→2025 합답3→9,고려·조선범위확대,배점상향아님. classify29행append.
NEXT: EX-history-20241F 미완료26문항 원본대조→필요정제보완→유형분류. 20241M·20251M 및 기존수용자료 반복금지.
261008 EX-history-20241F 26ID/7면/100점 proposal완료. 기존20+후보6,누락·중복·인용경고0,선택/단답학교키대조. 조선후기영역ID미발급·후보확장판정 분리. classify26행append.
NEXT: EX-history-20251F 30문항 원본대조→필요정제보완→유형분석. 완료된한국사3회차 반복금지.




