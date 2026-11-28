# EX-math1-20242F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 7장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-math1-20242F.json |
| B 전수 대조 | meta items N=22 = 배정 M=22, 중복 0, 배점 합 100.00 (gate: output/261011/261011_math1_20242F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p02~p07 전 문항 직독. transcript에서 결함 3건을 발견했고, 말미 보완 절에 정정으로 append했다(본문 보존). ① 문항 번호가 지면에 인쇄되어 있는데 「인쇄 없음」으로 기술됨. ② 22번 발문의 A·B가 뒤바뀜 — 지면 「B의 곱이 0일 때 A의 합」, 공식 키 10과 계산으로 교차 확인. ③ 배점 합 「96.0」 오기 — 인쇄값 합 100.00. 수식 복원 117건은 이미지와 일치. 그림 필수 2·20 판독 일치. 보완 후 BLOCKED 0.
- D 누출: transcript F-/NEW-/Tier/함정/변형축 grep 0건.
