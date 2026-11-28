# EX-english-20252F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 14장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-english-20252F.json |
| B 전수 대조 | meta items N=33 = 배정 M=33, 중복 0, 배점 합 100.0 (gate: output/261011/261011_english_20252F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p02~p14 전 문항 직독. 밑줄·ⓐⓑ(1-2·3·8·23~25), [A][B] 구획(3-4·6·서답2), (A)~(D)·(a)~(e)(10-11), 요약문(12·26), <조건>(서답1·2·4·5), 배점 33건 모두 transcript와 일치.
- 보완(transcript 말미 「261011 이미지 대조 보완」 append): 서답형5 밑줄 문장 유실 → 문장 기록. 15~18번 빈칸 밑줄 유실 → 위치 기록. meta.pages 13(본문)→14(표지 포함).
- D 누출: transcript T-/W-/NEW-/Tier/함정/변형축 grep 0건.
