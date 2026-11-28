# 단일 모델 모드 정책 — Opus 전용 / Astra 전용 · 1차 정제는 사람 (260914)

근거: 사용자 지시(260914) — 「오퍼스만으로 제작할 경우, omx의 astra로만 제작할 경우를 수정해줘. 각각 해당
모델로만 사용하도록 강제해줘. 그리고 1단계의 정제는 사람과 저렴한 AI가 담당할거야. 그러기에 너는 해당 작업을
사람에게 요청해야해. 너는 해당 데이터의 정합성을 감사하고 이를 기반으로 유형 분석만 진행할거야.」

이 문서는 모델 배정과 정제 담당에 관한 종전 서술(260910 「Astra 단독 운영」 특칙, `AGENTS.md`의 「Opus 불가 시
Astra 대체」 특칙, Codex/OMX ⇄ 외부 Claude Code Opus 역할 분담, Sol 팀 실험)보다 우선한다. 내용 검증 기준·
자(two-key)·append-only·작성/감사 분리는 바꾸지 않는다.

## 1. 두 모드

| | `opus-only` | `astra-only` |
|---|---|---|
| 실행 호스트 | Claude Code | Codex/OMX |
| 메인 루프 | Claude Opus | `gpt-6-astra` |
| 역할 13종(`.claude/agents/*.md`) | Claude Code 서브에이전트 — 전부 `model: opus` | 같은 정의를 책임 지침으로 읽고 Astra가 수행 |
| 독립 단계(맹목 풀이·감사·판정) | Opus 서브에이전트(발주는 CLAUDE.md 규격 ⑥) 또는 사용자가 연 새 Claude Code 세션 — 깨끗한 컨텍스트 | 깨끗한 Astra 컨텍스트, 순차 |
| 금지 모델 | Opus 외 Claude 모델(Sonnet·Haiku 등), Codex/OMX의 모든 모델 | Astra 외 모델(Sol·Luna·Terra 등), Claude의 모든 모델 |
| 강제 장치 | `.claude/settings.json` — `model: opus`, `env.CLAUDE_CODE_SUBAGENT_MODEL=opus`, `env.CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`(내장 Explore·Plan 포함 모든 서브에이전트를 opus로 고정, Claude Code v2.1.257+) · 에이전트 13종 `model: opus` · `tools/check_assurance_contract.py` 검사 8 | 사용자 전역 `~/.codex/config.toml`의 `model = "gpt-6-astra"`(260914 실측) · `.codex/agents/*-sol.toml` 발주 금지 · 실행 모델 런타임 확인 |

모드는 실행 호스트가 정한다 — 사용자가 어느 호스트에서 작업을 시작하느냐가 곧 모드 선택이다.
설정 파일은 기본값을 고정할 뿐이다. `/model`·`--model`·`ANTHROPIC_MODEL`(Claude Code)이나 `-m`(Codex)으로
세션에서 바꿀 수 있으므로, 실제 강제는 아래 §2(b)의 착수 전 확인이 진다.

## 2. 강제 규칙

- **(a) 모드 선언** — 다단계 작업의 WIP·PRD frontmatter에 `model_mode: opus-only | astra-only`를 적는다.
  진행 지도 `Team` 줄은 `lane = <실제 관측 모델>`로 적는다.
- **(b) 실행 모델 확인** — 착수 시 호스트가 보여 주는 **실제 모델**로 확인한다(Claude Code: 시스템 모델 ID·
  `/model`, 실행 중 서브에이전트는 `/tasks`의 모델 표시 / Codex/OMX: 런타임 모델 표시). 설정 파일·요청값은
  실행 증거가 아니다. 확인할 수 없거나 모드와 다르면 착수하지 않고 `▲ blocked — model mode violation
  (<관측 모델>)`. 호스트가 서브에이전트 모델을 다른 모델로 대체했다고 경고하면 그 반환은 게이트 근거에서 뺀다.
- **(c) 대체·하향 금지** — 지정 모델을 쓸 수 없거나 quota가 소진되면 다른 모델로 이어 가지 않는다.
  CLAUDE.md 규격 ⑤대로 진행분을 저장하고 `HOLD — resource exhausted`. 종전 「Opus 불가 시 Astra 대체」와
  「1차 분류에 terra 사용」 특칙은 폐지한다.
- **(d) 교차 금지** — 한 산출물(코퍼스 유닛의 감사·분석, 문항 세트, 예측 보고서)의 작성 → 독립 검증 → 판정 →
  배포는 한 모드 안에서 끝낸다. 다른 모드 모델에 감사·판정·맹목 풀이를 넘기거나 그 결과를 게이트 근거로
  인용하지 않는다. CLAUDE.md ①·①-c의 교차 회람(`[CC 회람]` Codex→Claude, `[Codex/OMX 지시]` Claude→Codex)은
  비활성이며, `analysis/REV_GUIDE.md` §6-b·§6-c의 필드·작성 태도는 **같은 모드의 별도 세션**에 넘길 때만 쓴다.
  승인이 끝난 정본(카탈로그·HARVEST_LOG 등)은 어느 모드가 만들었든 입력으로 쓸 수 있다. 진행 중 산출물의 모드
  전환은 사용자만 정하며, 전환하면 남은 게이트는 새 모드에서 수행하고 이전 모드의 미완 판정을 통과 근거로
  쓰지 않는다.
- **(e) 독립성** — 같은 모델이라도 작성 컨텍스트와 감사·판정 컨텍스트를 분리한다. 맹목 풀이에는 문제와 허용
  참고자료만 주고 정답·해설·작성자 결론은 주지 않는다. 허용·금지 입력, 실제 읽은 파일, 실행 모델, 입력·산출물
  해시, 문항 ID 전수 커버리지, 감사 결과와 수정 후 재검증을 기록한다. 자기검산을 독립 감사로 표시하지 않는다.
- **(f) 호스트 배경 기능** — 대화 제목·요약 같은 호스트 내부 기능은 파이프라인 역할이 아니다. 산출물·판정·
  원장에 들어가는 내용은 전부 모드 모델이 만든다.

## 3. 1차 정제는 사람이 한다

- 정제(원본 PDF화·페이지 렌더·`transcript.md` 전사·`verify_log.tsv` transcribe/unreadable 행·`meta.yml` 채움)는
  **사람**이 한다. 사람은 저가 AI를 자기 도구로 쓸 수 있다 — 이것이 §2의 유일한 예외이며, 시스템(메인 루프·
  서브에이전트)은 그 AI를 호출·발주하지 않는다. 사용한 AI는 `meta.yml: method`와 verify_log `actor =
  refiner-ai`(모델명은 `reason`)로 적어 달라고 요청한다. 사람이 직접 적은 행은 `actor = refiner-human`.
- 시스템 AI는 두 모드 모두 정제를 **수행하지 않는다** — `corpus/<ID>/transcript.md`·`meta.yml`·`verify_log.tsv`의
  transcribe 행과 `corpus/_images/<ID>/`를 쓰지 않는다. 정제가 늦어도 대신 하지 않고 `HOLD — 정제 대기(사람)`로 둔다.
- 시스템 AI의 일은 셋뿐이다: ① 정제 요청서 발행(§4) ② 정합성 감사(§5) ③ 감사 통과분의 유형 분석(`type-proposer`).
  ①·②는 `type-extractor`가 맡는다(260914 역할 변경 — 원장 `actor` 값 보존을 위해 이름은 유지).

## 4. 정제 요청서 (`type-extractor`)

대화창에 복사 가능한 블록 `[정제 요청] YYMMDD — <코퍼스ID>`로 출력하고 같은 내용을
`analysis/refine/<YYMMDD>_<코퍼스ID>_request.md`에 저장한다. 필드:

1. 코퍼스ID(메인 루프 부여 — `docs/DATA_STANDARD.md` §1.3 정규식 통과 실측) · 자료 등급 · 회차
2. 원본 경로·파일 목록, 페이지 수, 표지가 선언한 문항 수·총점(실측, 못 재면 `⚠️미확인`)
3. 산출물 4종의 경로와 규격 — `corpus/_README.md` 1차 정제 게이트·§2-a P-지문·§2-b 유형 우선 판독,
   `docs/DATA_STANDARD.md` §5.7·§5.7-A. 사람이 쓸 수 있는 도구: `tools/build_corpus_unit.py`·`tools/hwp2md.py`·
   `tools/render_hwp_pages.py`
4. 금지 — 유형ID·변형축·함정·Tier 기재, 값 추측(판독 불가는 `unreadable` 행)
5. 기록 — verify_log `actor`(`refiner-human` / `refiner-ai`), `meta.yml: method`의 도구·AI 모델명
6. 완료 신호 — 사람이 「정제 완료 <코퍼스ID>」를 알리면 §5 감사를 시작한다

## 5. 정합성 감사 (`type-extractor`, 유닛 1건을 한 번에)

내용 결함을 숨길 수 있는 것만 본다(`docs/ITEM_DELIVERY_WORKFLOW.md` §2 — 미관 검사·반복 재판독 없음).

| 축 | 검사 | 결함 시 |
|---|---|---|
| A 완비 | 4종 존재 · `meta.yml` 필수 필드(`transcribed_at`·`render_dpi`·`render_tool`·`confidence`·`pages`·`items`) · `pNN.png` 수 = 원본(PDF화본) 페이지 수 | 반려 |
| B 전수 대조(원칙 11-a) | 원본 선언 문항 수 N · 전사 문항 ID M · `meta.yml: items` 병기, 누락·중복·추가 목록, 배점 합계 = 선언 총점 | 반려 |
| C 유형 정보 충실도(원칙 13-a) | 전 문항을 페이지 이미지와 대조 — 발문 요구 행동·수식 구조와 표기·`<조건>` 박스·선택지 구조·자료 공유·배점대·도표 링크(HWP `imgrefs` 해소) | 그 문항 `BLOCKED` |
| D 누출·예외 | `transcript.md`에 유형ID·변형축·함정·Tier 기재 0(명령+출력) · 인용 산문 지문은 §2-a 형식 | 누출은 반려, §2-a 위반은 그 문항 `BLOCKED` |

- 개별 수치는 차단 사유가 아니다(원칙 13-b). 어긋나면 관측으로 적고 넘어간다. 13-c 예외 수치만 C로 본다.
- 판정: `PASS` · `PASS(BLOCKED n)`(문항 단위 결함만 — `type-proposer`는 그 문항을 `BLOCKED`로 둔 채 진행) ·
  `반려`(A·B 결함 또는 D 누출).
- 반려·`BLOCKED` 문항은 **수정 요청서**(체크박스 `- [ ]` — 문항·페이지·무엇이 틀렸고 이미지에 무엇이 보이는가)를
  요청서 파일에 날짜 절로 덧붙여 사람에게 되돌린다. AI는 정제물을 고치지 않는다(원칙 8).
- 수정 후 재감사는 바뀐 문항과 B축만 다시 본다.
- 감사서 `analysis/refine/<YYMMDD>_<코퍼스ID>_intake_audit.md`에 명령과 출력(카운트·ID 목록)을 증거로 싣는다
  (원칙 11). 실행하지 못한 검사는 통과가 아니라 `▲ blocked`다.

## 6. 폐지·비활성 목록 (260914)

- `AGENTS.md` 「사용자 승인: Opus 불가 시 Astra 대체 특칙」(terra 사용 포함) — 폐지
- 260910 특칙의 「Astra 팀장·Sol 보조」 대안 — 폐지. Astra 전용 모드에서 Sol은 어떤 레인에도 없다
- Codex/OMX ⇄ 외부 Claude Code Opus 역할 분담과 교차 회람 — 비활성
- Sol 팀 실험(`docs/OPUS_ASSURANCE_TEAM.md` · `docs/CODEX_TEAM_ASSURANCE_GUIDE.md` ·
  `docs/OPUS_TEAM_EVALUATION_RELAY_TEMPLATE.md` · `.codex/agents/*-sol.toml`) — 비활성, 이력으로 보존
- `type-extractor`의 전사 업무 — 사람에게 이관. 정의는 요청·감사 전용으로 재작성
- `analysis/catalog/AUTHORING_GUIDE.md` §2 하이브리드 모델 권장(Sonnet 대량 + Opus 꼬리) — 폐지

## 동반 갱신 목록 (CLAUDE.md 원칙 10)

`CLAUDE.md`(원칙 1·작업 흐름표·규격 ①·⑤·260914 절) · `AGENTS.md` · `README.md` ·
`analysis/REV_GUIDE.md` §0·§3·§3-b·§5·§6-b·§6-c · `docs/ASTRA_EXECUTION_POLICY.md` ·
`docs/ITEM_DELIVERY_WORKFLOW.md` · `docs/SESSION_HANDOFF_GUIDE.md` · `docs/DATA_STANDARD.md` §5.7·§5.7-A ·
`corpus/_README.md` · `analysis/DOC_LOCATION.md` §3-1 · `analysis/catalog/AUTHORING_GUIDE.md` §2 ·
`.claude/agents/*.md` 13종 · `.claude/settings.json` · `tools/check_assurance_contract.py`(검사 8)

독립 세션 전환은 `docs/SESSION_HANDOFF_GUIDE.md`를 따르되, 목적지는 언제나 같은 모드의 모델이다.
