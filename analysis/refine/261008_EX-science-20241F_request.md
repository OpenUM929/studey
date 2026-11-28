# [정제 요청] 261008 — EX-science-20241F

기출 1차 자료, 2024-1F 통합과학. 기존 전사 보완이며 전면 재전사·재분류 요청이 아니다.

- 원천: `origin_data/2024_1학기_1학년_기말/2024_1학기_기말_1학년_통합과학_고사원안.hwp`
- 인쇄 선언8쪽, 물리쪽수 미확인. 선택1~24+단답1~7=31문항, 배점100점(32표식; 단답3 소문항2개).
- 결손: corpus 페이지0, 원본 수식 객체32개가 기존 변환에서 누락. 영향 문항 선택2·4·5·8·9·11·24, 단답2·3. 원본 방정식 대조는 `output/261008/source_check/science_20241F/` 참조.

## 반환물
- corpus/_images/EX-science-20241F/pNN.png: 표지 포함 실제 전 페이지, 최소130dpi(160권장).
- corpus/EX-science-20241F/transcript.md: 기존 원문 보존, 빠진 식·기호·그래프 축·표 대응 보완.
- 같은 폴더 verify_log.tsv: transcribe/unreadable만 append; 실제 사람/사람 운용 도구 명시.
- 같은 폴더 meta.yml: 실제 pages·render_dpi·render_tool·transcribed_at·method 보완; items31 재확인.

기준: docs/DATA_STANDARD.md §5.7·5.7-A, corpus/_README.md 정제 게이트.
유형ID·변형축·함정·Tier를 전사에 넣지 않는다. 추정 복원 금지, 불명확은 unreadable. 선지·발문·식 구조·그림 연결·배점은 정확히 보존한다. 개별 숫자 불명확은 구조 결손과 분리한다.

반환 시 31ID 누락·중복·초과,100점,원본 페이지 및 유형 정보 전수 대조 후 감사한다. 현재 RETURN이며 분류 게이트 미통과. 최신 AGENTS의 사람 정제 경계에 따라 시스템이 corpus를 수정하지 않았다.
