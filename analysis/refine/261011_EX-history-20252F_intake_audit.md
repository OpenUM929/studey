# EX-history-20252F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 7장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-history-20252F.json |
| B 전수 대조 | meta items N=29 = 배정 M=29, 중복 0, 배점 합 100.0 (gate: output/261011/261011_history_20252F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p02~p07 전 문항 직독. 변환에서 자동 번호(선택형 1~23·선지 다수)가 유실되어 transcript만으로는 문항 경계가 불명 → 말미 보완 절에 이미지 기준 「번호 ↔ 발문 시작 행」 대응표를 append. 7번 선지 연표(BIN0005, 6사건 5칸)가 변환에서 줄 단위로 흩어진 것을 보완 절에 복원. 배점 표식은 인쇄값·정답 PDF 배점 열과 일치(선택 80 + 단답 20). 보완 후 BLOCKED 0.
- D 누출: transcript F-/NEW-/Tier/함정/변형축 grep 0건.
