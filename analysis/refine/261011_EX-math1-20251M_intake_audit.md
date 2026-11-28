# EX-math1-20251M 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 8장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-math1-20251M.json |
| B 전수 대조 | meta items N=22 = 배정 M=22, 중복 0, 배점 합 100.00 (gate: output/261011/261011_math1_20251M_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p03~p08 전 문항 직독(p02는 빈 면). 변환 transcript에 수식 객체 167개가 빠져 문항 판독이 불가능했다 → 배포용 문서 복호 후 EQEDIT 167개를 추출(output/261011/eq_math1_20251M.json)해 이미지와 대조하고, 말미 보완 절에 문항별 복원문 22건을 append(본문 보존). 배점 22건 = 지면 인쇄값(서술 40 + 단답 60 = 100). 그림 1건(17번) 일치. 보완 후 BLOCKED 0.
- D 누출: transcript F-/SM-/NEW-/Tier/함정/변형축 grep 0건.
