# EX-korean-20242F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 13장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-korean-20242F.json |
| B 전수 대조 | meta items N=30 = 배정 M=30, 중복 0, 배점 합 100.0 (gate: output/261011/261011_korean_20242F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p02~p13 전 문항 직독. <보기>·자료표(1번 5쌍), 밑줄 ㉠~㉤·ⓐ~ⓔ(5·7·17·14·16·단답5), 공유 지문 블록 머리([선택형 n번, 단답형 m번]), 선택 24 배점, 단답 6(3+3+3+3+4+4) 모두 transcript와 일치.
- 관측: 배점은 선택형정답.pdf 국어 열과 transcript 인쇄값 일치. 단답 배점은 인쇄값(단답1~2 「각 3점」).
- D 누출: transcript K-/NEW-/Tier/함정/변형축 grep 0건.
