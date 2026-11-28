# EX-english-20251F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 14장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-english-20251F.json |
| B 전수 대조 | meta items N=31 = 배정 M=31, 중복 0, 배점 합 100.0 (gate: output/261011/261011_english_20251F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: 렌더 14면 = 표지1 + 본문13(인쇄 「총 13쪽」). 문항 번호·배점 표식 = 지면(선택 26 + 서답 5, 합 100). 밑줄 표지 ⓐ~ⓔ·①~⑤ 보존(3개 이상 표지 줄의 ①~⑤ 결손 검사 0 — 11번 둘째 단락은 ③~⑤만 있는 연속 단락으로 정상). 7·8번 공유 지문(L120–124)에 번호 머리가 없으나 내용은 완전. 면 배치는 「*뒷면에도 문제가 있습니다」 표지 + 축소 이미지(p09·p11은 저해상 판독 — 보고서 열린 문제). BLOCKED 0.
- D 누출: transcript T-/W-/NEW-/Tier/함정/변형 grep 1건(72행) — 원문 <조건>의 「변형 없이 활용할 것」이며 분류 누출 아님.
