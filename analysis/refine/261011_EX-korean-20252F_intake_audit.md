# EX-korean-20252F 정합성 감사 (261011)

- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.
- 판정: **PASS**

| 축 | 결과 |
|---|---|
| A 완비 | transcript·meta·verify_log·pNN.png 14장(HWP PageCount) 존재. 렌더 증거 output/261011/render_EX-korean-20252F.json |
| B 전수 대조 | meta items N=31 = 배정 M=31, 중복 0, 배점 합 100.0 (gate: output/261011/261011_korean_20252F_gate.json) |
| C·D | 아래 관측. transcript 분류 누출 0 |

- C 유형 정보: p02~p14 전 문항 직독. 중세 국어 지문(1~8·서답2)은 변환에서 옛한글·방점이 유실·분절되어 그대로는 4·5번 선지가 판독 불가였다 → transcript 말미 「261011 이미지 대조 보완」에 선지·밑줄 표지를 이미지 기준으로 append(본문 보존). 보완 후 전 문항 판독 가능 — BLOCKED 0.
- 관측: 머리의 「배점 표식 0건」은 변환 계측 오류(본문 「(3점)」 인쇄). 배점은 정답 PDF와 일치. 15·16번 밑줄 대상, 24번 광고 이미지 내용도 보완 절에 기록.
- D 누출: transcript K-/NEW-/Tier/함정/변형축 grep 0건.
