# EX-science-20241M 정합성 점검
작성: 메인 루프(Codex/OMX = gpt-6-astra), 사용자 직접 정제 수행 예외(261008). 독립 감사 아님: 정제 작성자가 수행한 intake 자기점검이다.
판정: 내용·구조 점검 PASS, 독립 감사 미실시. 이 결과로 작성자 분류 proposal을 진행하며 독립 승인으로 사용하지 않는다.

A: HWP PageCount8 = 표지1 + 인쇄 본문7, p01~p08 실물 전부 열람. 160dpi,1619×2293. PDF SaveAs 실패 후 CreatePageImage 직접 출력 성공; 임의 HTML 조판을 원본 페이지로 쓰지 않았다.
B: 원본 선택24+서술4=28, 전사28,meta28. expected/observed는 output/261008/261008_science_intake_gate.json. 누락/추가/중복0. 선택60+서술40=100. 선택형 공식 답안 PDF의 합계60 및 배점24개와 일치; 서술은 원문4+6,3+3+4,10,4+3+3.
C: 전8면과 기존 전사 대조, EqEdit85개 원본 스크립트 보완 및14번 분수 배치 복원. 옛 전사는 삭제하지 않고 §3 우선 참조. 선택8~12 기호·전하·관계식,서술2·4 조건 복구. 유형정보 BLOCKED0.
D: 전사는 문제 원문·수식·지면 연결만 포함, 유형ID·Tier 배정 없음. 신규 분류는 output에만 기록.
검증: Python의 transcript 본문 기대ID 추출·집합/배점/수식수 assert, exit0. fresh check warnings0. 원천 변환 단계의 deprecation·xmllint 경고 및 PDF 저장 실패는 이력으로 보존하며 이 검사를 독립 zero-warning 전체 파이프라인으로 확대하지 않는다.
