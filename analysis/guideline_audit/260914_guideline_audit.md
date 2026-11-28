# 지침·서브에이전트 개정 종합 감사 — 260914

| 항목 | 값 |
|---|---|
| 작성자 | 메인 루프 — Claude Code, `claude-opus-5` (`opus-only` 모드) |
| 등급 | **self-check(작성자)** — 독립 감사 아님. 독립 재감사는 §8의 Astra 재감사로 수행한다 |
| 대상 | 260914 두 작업: **A** 자잘한 확인·A4 용지 맞춤 삭제 / **B** 단일 모델 모드(Opus 전용·Astra 전용) + 1차 정제 사람 이관 |
| 기준 커밋 | `bccb229` (두 작업 모두 **미커밋** — 수정 내역은 `git diff bccb229 -- <파일>`로 재현) |
| 동결 시점 | §4 해시표는 이 문서·`REV_LOG` 행·WIP를 **제외한** 시점의 값(REV_GUIDE §6-b (f-1)) |
| 원본 검토서 | A: `analysis/rev/260914_micro_check_a4_removal_audit.md` · B: `analysis/rev/260914_model_mode_human_refine_audit.md` |

> **읽는 순서(재감사자용)** — 독립성을 위해 §1(지시 원문)·§4(동결 입력)·§8(재감사 지시)만 먼저 읽고,
> §8의 U1~U8을 스스로 판정한 **뒤에** §2·§3·§5·§6(작성자 결론)을 열어 대조한다.

---

## 0. 한눈에

- **A.** 멈춤과 데이터 낭비를 만들던 절차를 지침에서 지웠다: 고정 슬라이스(≤10문항 등)와 슬라이스마다 WIP 기록,
  컨텍스트 60% 정지, 재개 시 전수 재해시, 배포 게이트마다 스냅숏·게이트별 발주, 발주 전 「직전 작업 실소요」 확인,
  미관 스윕(정답 볼드·중복 `---`), A4 인쇄 사본. 정답·유일성·해설·채점·신규성·범위·난도·ID 전수 대조와
  작성/감사 분리·two-key·append-only는 그대로 뒀다.
- **B.** 작업은 `opus-only`(Claude Code — 메인과 서브에이전트 전부 Opus) 또는 `astra-only`(Codex/OMX — 전부
  `gpt-6-astra`) 한 모드로만 한다. 모델 대체·하향·교차는 금지. 1차 정제(전사)는 사람(+사람이 운용하는 저가 AI)이
  하고, AI는 **정제 요청서 → 정합성 감사 → 유형 분석**만 한다.
- **게이트.** `check_assurance_contract.py` exit 1 / 11건 — 전부 두 작업 이전부터 있던 무관 실패, **신규 0**.
  재도입 방지 검사 7·8은 개정 전 규정(HEAD)을 잡고 현재 규정은 통과한다(§5).

## 1. 사용자 지시 원문

- **A (260914):** 「현지 지침과 서브 에이전트를 수정했어. 이유는 너무 쓸데 없이 자잘하게 작업을 진행하면서
  멈춘다거나, 불필요한 작업을 진행하면서 데이터를 다 낭비해. 그래서 A4용지 맞추는 기능과 자잘하게 확인하는 부분을
  제외했어. 너는 지금부터 지침 및 서브에이전트 프롬프트 프로젝트 관리자와 고등학교 문제 출제 위원이 되어서 현재
  우리 시스템의 지침과 서브에이전트에서 내가 말한 요소들을 삭제해줘. 각 단계별로 이에 대한 감사가 필요해」
  (사용자 선행 편집: 커밋 `bccb229`의 `docs/ITEM_DELIVERY_WORKFLOW.md` — 명세로 사용)
- **B (260914):** 「이번에는 오퍼스만으로 제작할 경우, omx의 astra로만 제작할 경우를 수정해줘. 각각 해당 모델로만
  사용하도록 강제해줘. 그리고 1단계의 정제는 사람과 저렴한 AI가 담당할거야. 그러기에 너는 해당 작업을 사람에게
  요청해야해. 너는 해당 데이터의 정합성을 감사하고 이를 기반으로 유형 분석만 진행할거야. 지침과 서브에이전트를
  수정해줘」
- **이 문서 (260914):** 「전체 내용과 수정 내역을 지침 감사 폴더를 만들어서 오늘자 md 파일로 만들어줘. astra를
  통해서도 재감사 진행하게」

## 2. 작업 A — 자잘한 확인·A4 삭제

### 2-1. 삭제·유지 기준

| 구분 | 내용 |
|---|---|
| **삭제** | A4 용지 맞춤·인쇄 조판 사본 생성·대조 / 고정 슬라이스(≤10문항·≤10쪽·≤5등급)와 슬라이스마다 WIP 행 / 컨텍스트 잔량 60% 정지 / 재개 시 변하지 않은 입력 전수 재해시·quota 재조회 / 배포 게이트마다 스냅숏 전체 갱신·게이트별(1~2개) 발주 / 발주 전 「직전 동종 작업 실소요」(기록이 없으면 늘 「부족」이 되어 미세 발주 유발) / 미관 스윕(AUTHORING_GUIDE 1-B #5 정답 볼드, #7 연속 `---`) |
| **유지** | 정답·유일성·조건 충분성·해설 중간식·채점기준 배점합·신규성(N축)·범위·난도 / 원본 N = 산출물 M 전수 ID 대조 / 작성·감사 분리, two-key, append-only / quota 실제 소진 시 `HOLD — resource exhausted` / `resume audit`(「WIP `NEXT` + 손댈 파일 변경 여부」 1회 확인으로 축소) / 발주 전 잔여 2값(remaining context, 관측 reset) / 1-B #4·#6 / 품질감사 **A4축**(서술형 채점기준 — 용지 A4 아님) |
| **범위 밖** | `output/test2/260830/_build_print.py`(과거 A4 산출물, 보존) · `.codex/agents/*.toml`(구 Sol 보관본) · two-key 자 3종(REV_GUIDE §5) |

### 2-2. 파일별 수정 내역

| 파일 | 수정 |
|---|---|
| `CLAUDE.md` | 「문제 완성본 관리」 인쇄 사본 대조 의무 → 「A4 용지 맞춤·인쇄 조판 사본은 260914에 폐지」 / 흐름표 배포 행 「⑥-b 예산 실측, 게이트마다 스냅숏 갱신」 → 「세트 1건을 한 작업으로, 게이트마다 멈추거나 스냅숏을 다시 쓰지 않음」 / 규격 ② 「미세 분할 폐지」 — 세트·문서·유닛 1건을 한 번에, WIP는 착수·종료·실제 중단 직전만, 「슬라이스 표」→「진행 표」 / 규격 ⑤ 60% 정지 폐지, `resume audit` 1회 가벼운 확인 / 규격 ⑥ (b)③ 폐지 → 두 값, (c)2 「큰 단위 2~3개 분할」 |
| `AGENTS.md` | 「260914 scope limit」 문단(문항 작업은 세트 단위, 파일럿→웨이브는 정제·실험 한정) / 필드 누락 BLOCKED → 리더가 채움 / 「slice checkpoints」→「WIP checkpoints」 / 발주 대안 (2) 큰 단위 / 60%·재개 문단 교체(`HOLD — resource exhausted`·`resume audit`·`never busy-wait` 표식 유지) |
| `.claude/agents/*.md` 13종 | 「Runtime protocol」·「Continuity」 절을 「한 번에 수행 · WIP 착수/종료/중단 직전 · 60% 정지 없음 · quota 소진 시 HOLD · resume audit 1회」로 교체. 고유 문장(relay receipt, rev-writer 회람 작성, item-writer `<task>` 고유성, solve-back 유일 예외) 보존. `item-writer` 규칙 7: live 검사 7종, #5·#7 폐지 |
| `.claude/agents/item-quality-auditor.md` | 「Slice checkpointing」·context guard 불릿 → Checkpoint·Continuity 불릿(진행 중계 유지) |
| `.claude/agents/set-release-manager.md` | G8 「인쇄되는 자리」→「본문에 실제로 들어가는 자리」 / 2-A 「발주와 저장」 재작성(세트=한 작업, 게이트별 발주 없음, 스냅숏은 착수 1회·반영 시 `writes_applied` 추가·종료 1회) / §4-2 / §5 체크리스트 2행→1행 / 6-A `prior_run_cost` 삭제 / §6 60% 교체(배포 재개 특칙 — 세 원장 일치 — 유지) |
| `analysis/DOC_LOCATION.md` | 「(인쇄·배포용)」→「(배포용)」 / `output/test2/` 인쇄 HTML 사본 행 → 폐지 문장 / 이력 |
| `analysis/REV_GUIDE.md` | 「the slice checkpoint」→「the checkpoint」 / §6-c 「checkpoint per slice」→「at start, finish, and interruption (not per slice — 260914)」 |
| `analysis/wip/_README.md` | 「슬라이스 표」→「진행 표(착수·종료·중단 직전에만 기록 — 260914)」 |
| `analysis/catalog/AUTHORING_GUIDE.md` | 1-B 「이 7가지」, #5·#7 행 취소선 + **260914 폐지**(행 보존), 「위 4·6은」, 이력 |
| `docs/ITEM_DELIVERY_WORKFLOW.md` | §2 A4 기능 폐지 명시(품질감사 A4축 유지 명시) / 「260914 추가 폐지」 불릿 |
| `docs/CODEX_TEAM_ASSURANCE_GUIDE.md` · `docs/GLOBAL_GUIDANCE_CONTINUITY.md` | 60% 문장과 무거운 재개 감사 문구 교체 |
| `tools/check_assurance_contract.py` | CLAUDE.md 표식 → 「미세 분할 폐지」, GLOBAL 표식 → 「remaining-context percentage」, **검사 7** 신설(폐지 문구 9종이 규정 19파일에 재등장하면 FAIL) |
| `~/.codex/AGENTS.md` (저장소 밖) | `sync_global_continuity_guidance.py --install`로 갱신, 백업 `AGENTS.md.20260914-092416.bak` |

## 3. 작업 B — 단일 모델 모드 + 사람 정제

### 3-1. 결정 사항

| 항목 | 결정 |
|---|---|
| 정본 | `docs/MODEL_MODE_POLICY.md` 신설 — §1 두 모드 · §2 강제 규칙 (a) 모드 선언 (b) 실행 모델 확인 (c) 대체·하향 금지 (d) 교차 금지 (e) 독립성 (f) 호스트 배경 기능 · §3 사람 정제 · §4 정제 요청서 · §5 정합성 감사 · §6 폐지 목록 |
| `opus-only` 강제 | `.claude/settings.json` 신설 — `model: opus`, `CLAUDE_CODE_SUBAGENT_MODEL=opus`, `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`(내장 Explore·Plan 포함 전 서브에이전트 고정 — 공식 문서 code.claude.com/docs/en/sub-agents 확인) + 에이전트 13종 `model: opus`(sonnet 5종 전환) |
| `astra-only` 강제 | `AGENTS.md` 역할 분담·배정표를 전 레인 `gpt-6-astra`로 재작성, Sol·Luna·Terra 금지, `.codex/agents/*-sol.toml` 발주 금지. 사용자 전역 `~/.codex/config.toml` `model = "gpt-6-astra"` 실측 |
| 대체·교차 | 지정 모델 불가 시 대체하지 않고 `HOLD`, 실행 모델 확인 불가 시 `▲ blocked`. 한 산출물은 한 모드 안에서 완결. 교차 회람(`[CC 회람]`·`[Codex/OMX 지시]`) 비활성 |
| 폐지 | `AGENTS.md` 「Opus 불가 시 Astra 대체 특칙」(terra 포함) · 「Astra 팀장·Sol 보조」 대안 · AUTHORING_GUIDE §2 하이브리드 모델 표 · Sol 팀 문서 3종(비활성 배너) |
| 1차 정제 | 사람(+사람이 운용하는 저가 AI). 시스템 AI는 정제하지 않는다. verify_log actor `refiner-human`·`refiner-ai` 신설 |
| `type-extractor` | 이름 유지(원장 actor 값 보존), **정제 요청서 발행 + 정합성 감사** 전용으로 전면 재작성. corpus 파일 쓰기 금지. 감사 축 A 완비 · B 전수 대조 · C 유형 정보 충실도 · D 분류 누출. 판정 `PASS` / `PASS(BLOCKED n)` / `RETURN` |
| `type-proposer` | 감사 `PASS` 뒤에만 착수, 감사 재수행 금지, 분류 중 발견한 유형 정보 결함은 해당 문항 `BLOCKED` + 사람에게 수정 요청 |
| 새 문서 위치 | `analysis/refine/<YYMMDD>_<ID>_{request,intake_audit}.md` (DOC_LOCATION §3-1) |

### 3-2. 파일별 수정 내역

| 파일 | 수정 |
|---|---|
| `docs/MODEL_MODE_POLICY.md` | **신설** (위 3-1) |
| `.claude/settings.json` | **신설** (Opus 강제 설정 3키) |
| `CLAUDE.md` | 원칙 1 「1차 정제 = 사람」 / 흐름표 「새 기출·부교재 도착」 행을 ① 정제 요청 → 사람 정제 → ② 정합성 감사 → ③ 1차 분류로 재작성 / 데이터 도착 게이트 행 「Claude Code PRD 검토」→「독립 PRD 검토(같은 모드 모델)」 / 재검토 행 arbiter 「(mode model, clean context)」 / 규격 ① 앞 교차 회람 비활성 배너 / 규격 ⑤ 「외부 Opus 예외」→「quota 소진은 모델 대체 사유가 아니다」 / 동반 갱신 목록 / 「260910 Astra 단독 운영」 절 → 「260914 단일 모델 모드」 절 |
| `AGENTS.md` | Actor division을 astra-only 전 역할 Astra로 재작성(교차 금지·대체 금지·정제는 사람) / set-release-manager 특칙 개정 / 페르소나 절 / 배정표 전 레인 Astra(정제 행 = 사람) / 「external Opus session」→「separate Astra session」 / 외부 Opus 파일럿 규칙 → 이력화 / Team-assisted evaluation 절 폐지 / External handoff → Separate-session handoff / Sol 적합성 문단 / 「외부 Opus 독립검증」→「독립검증」 / 재개 문단 / 「Opus 불가 시 Astra 대체 특칙」 폐지 / 동반 목록 / 260914 절 |
| `README.md` | `.claude/agents/` 행(13종, 두 모드) / 새 자료 경로 / corpus 해부도 / 데이터 흐름 3줄 / 260914 절 |
| `analysis/REV_GUIDE.md` | §0 반영 주체 / §3 도식(`[human]`·`[mode model]`) + 주석 / §3-b 추출 흐름 / forecast 저자 / §5 배우 표(`type-extractor` = 요청·감사, 사람 정제 행 신설, 「Claude Code Opus」 라벨 제거) / 대행 발동 조건 / §6-b 앞 비활성 배너 / §6-c executor / 이력 / 260914 절 |
| `docs/DATA_STANDARD.md` | §5.7 meta.yml Writer → 정제 담당 사람 / §5.7-A actor enum에 `refiner-human`·`refiner-ai` |
| `corpus/_README.md` | 해부도 문구 / 정제 게이트 담당 = 사람(0~3단계) + **4단계 정합성 감사** / 게이트 조건에 감사 PASS / 담당 문단 / 이력 |
| `analysis/DOC_LOCATION.md` | §1 WIP 설명의 「슬라이스」 잔재 정리 / §3-1 `analysis/refine/` 행 / §3 `analysis/guideline_audit/` 행(이 문서) / 이력 2줄 |
| `analysis/catalog/AUTHORING_GUIDE.md` | §2 「단일 모델 모드」 — 하이브리드 표 폐지(이력 보존) / 이력 |
| `docs/ASTRA_EXECUTION_POLICY.md` | Astra 모드 세부 문서로 재작성(Sol 대안 폐지, 정제는 사람) |
| `docs/ITEM_DELIVERY_WORKFLOW.md` · `docs/SESSION_HANDOFF_GUIDE.md` | 「깨끗한 Astra 컨텍스트」→「같은 모드 모델의 깨끗한 컨텍스트」, 모델 정본 참조 |
| `docs/OPUS_ASSURANCE_TEAM.md` · `docs/CODEX_TEAM_ASSURANCE_GUIDE.md` · `docs/OPUS_TEAM_EVALUATION_RELAY_TEMPLATE.md` | 「260914 비활성」 배너(본문은 이력 보존) |
| `.claude/agents/*.md` 13종 | 「260914 단일 모델 모드」 절로 교체 / sonnet 5종 → `model: opus` / `item-writer` 모델 정책(다른 모델이면 `▲ blocked`) / `type-proposer` 설명·도입·Read first(감사 PASS 선행)·규칙 3·절차 1 / `type-extractor` 전면 재작성 |
| `tools/check_assurance_contract.py` | 정책 표식을 `docs/MODEL_MODE_POLICY.md`·「단일 모델 모드」·「Sol 참여 금지」로 교체 / MODEL_MODE_POLICY·ASTRA·type-extractor 표식 / **검사 8** 신설(13종 `model: opus`, settings.json 3키, 폐지 문구 7종 재등장 FAIL) |

## 4. 동결 입력 — 두 작업의 변경 파일 34개

`git status` 기준, 이 문서·`analysis/REV_LOG.md`·`analysis/wip/mainloop_*`·`.omx/`·`.omo/`·`omx-*.bat`·`output/*`(§7) 제외.
+/−는 `git diff --numstat bccb229`로 두 작업 **합산**(미커밋이라 작업별 분리 불가). 신설 파일은 전체 줄 수.

| 상태 | 파일 | +/− | bytes | sha256(16) |
|---|---|---|---|---|
| 수정 | `.claude/agents/forecast-arbiter.md` | +23/−21 | 7263 | 835e3c65c39d3ada |
| 수정 | `.claude/agents/forecast-auditor.md` | +24/−22 | 6560 | 0a5d53942ee03235 |
| 수정 | `.claude/agents/forecast-reviewer.md` | +24/−23 | 6873 | 4fdd78f243fc6157 |
| 수정 | `.claude/agents/forecast-writer.md` | +23/−22 | 7175 | 4789ba6097a8d5a0 |
| 수정 | `.claude/agents/item-quality-auditor.md` | +20/−23 | 14694 | a6eb1422da56368a |
| 수정 | `.claude/agents/item-writer.md` | +34/−38 | 13618 | 052e5af491fe368b |
| 수정 | `.claude/agents/rev-arbiter.md` | +23/−22 | 9720 | d7880e8e9ca9ebf8 |
| 수정 | `.claude/agents/rev-auditor.md` | +22/−22 | 10718 | f8db9b58beead3f7 |
| 수정 | `.claude/agents/rev-writer.md` | +25/−24 | 10890 | bbe16fdcacf4601a |
| 수정 | `.claude/agents/set-release-manager.md` | +31/−53 | 25640 | 0721482083ed53cd |
| 수정 | `.claude/agents/solve-back-verifier.md` | +28/−27 | 11804 | 03726ec19fb56f6a |
| 수정 | `.claude/agents/type-extractor.md` | +121/−175 | 10671 | 7bf006124dc04349 |
| 수정 | `.claude/agents/type-proposer.md` | +39/−31 | 13261 | 53c73cfc9fa3a926 |
| 신설 | `.claude/settings.json` | +7/−0 | 124 | c32ae67eace9f3bb |
| 수정 | `AGENTS.md` | +58/−107 | 24162 | 858376e92e7a70f9 |
| 수정 | `CLAUDE.md` | +45/−43 | 48089 | e3a5a7202aeb3d54 |
| 수정 | `README.md` | +13/−12 | 14158 | 1e0c2b4c2fc7b457 |
| 수정 | `analysis/DOC_LOCATION.md` | +8/−3 | 11738 | 310c168e02123262 |
| 수정 | `analysis/REV_GUIDE.md` | +35/−25 | 51347 | ffee98e9518d5593 |
| 수정 | `analysis/catalog/AUTHORING_GUIDE.md` | +12/−5 | 14495 | b5c7eda373bb7cdf |
| 신설 | `analysis/rev/260914_micro_check_a4_removal_audit.md` | +84/−0 | 8393 | 7099bde06ca8fb44 |
| 신설 | `analysis/rev/260914_model_mode_human_refine_audit.md` | +69/−0 | 6151 | 220c4080fc4cdf1a |
| 수정 | `analysis/wip/_README.md` | +1/−1 | 968 | 65fbf13adaf0aac3 |
| 수정 | `corpus/_README.md` | +12/−6 | 9830 | f0221c7ff707c787 |
| 수정 | `docs/ASTRA_EXECUTION_POLICY.md` | +11/−13 | 3263 | e7a05b99a06c3e6c |
| 수정 | `docs/CODEX_TEAM_ASSURANCE_GUIDE.md` | +5/−2 | 6890 | a739a159b67f4279 |
| 수정 | `docs/DATA_STANDARD.md` | +4/−3 | 27297 | 9b9d6d3fa7253280 |
| 수정 | `docs/GLOBAL_GUIDANCE_CONTINUITY.md` | +2/−2 | 2014 | 1fae369444248a3e |
| 수정 | `docs/ITEM_DELIVERY_WORKFLOW.md` | +6/−4 | 13304 | 4e73fffe49e22ead |
| 신설 | `docs/MODEL_MODE_POLICY.md` | +113/−0 | 10794 | 210282871c7d70a2 |
| 수정 | `docs/OPUS_ASSURANCE_TEAM.md` | +9/−6 | 5466 | 545bb5a2ea6a4c41 |
| 수정 | `docs/OPUS_TEAM_EVALUATION_RELAY_TEMPLATE.md` | +3/−0 | 2983 | 6c5fa67f4c3c4f8b |
| 수정 | `docs/SESSION_HANDOFF_GUIDE.md` | +2/−2 | 4627 | 6da6f667a3ca7d7c |
| 수정 | `tools/check_assurance_contract.py` | +80/−11 | 15980 | 0bf0fa8d770a351f |

합계 34파일(에이전트 13 포함), 해시는 `python -c "import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest()[:16])" <파일>`로 재현.
해시가 다르면 동결 이후 누군가 바꾼 것이다 — 그 파일은 재감사 전에 `▲ blocked`로 보고한다.

## 5. 게이트 증거 (이 문서 작성 직전 재측정)

```
$ python tools/check_assurance_contract.py                 → exit 1, "assurance-contract: 11 failure(s)"
  기준선 11건 = WIP 형식 8 + ruler gate 3 (아래 목록). 두 작업의 신규 실패 0 — PASS 아님.
    FAIL analysis/wip/260910_astra_fallback_policy_proposal.md: status 'pending' outside [...]
    FAIL analysis/wip/260910_astra_fallback_policy_proposal.md: no NEXT: line
    FAIL analysis/wip/260910_info_astra_pilot_questions.md: no status: field
    FAIL analysis/wip/260910_info_astra_pilot_questions.md: no NEXT: line
    FAIL analysis/wip/mainloop_260907_info_onboarding.md: status 'active' outside [...]
    FAIL analysis/wip/RESUME.md: no status: field
    FAIL analysis/wip/RESUME.md: no NEXT: line
    FAIL analysis/wip/solve-back-verifier_260912_info_ab50_policy_key.md: status 'blocked; Session: HOLD …' outside [...]
    FAIL ruler gate: regen_rubric_values.py exit=1 (expected 0)
    FAIL ruler gate: detector did not prove its own detection power (원칙 12-d)
    FAIL ruler gate: ruler is stale -- ?

$ 재도입 방지 검사의 검출력 (검사 7·8의 문구 × 같은 범위, HEAD 본문 vs 작업 트리)
  HEAD(bccb229): check7 hits=31 files=18 | check8 hits=30 files=17 | agents model:sonnet=5
  WORK         : check7 hits=0  files=0  | check8 hits=0  files=0  | agents model:sonnet=0

$ grep -n "^model:" .claude/agents/*.md | grep -vc "model: opus"   → 0
$ python tools/textpatch.py --self-test                        → seeded=10 undetected=0
  ([WARN] 1줄은 혼합 개행 fixture의 의도적 음성 사례)
$ python tools/sync_global_continuity_guidance.py --check      → PASS sha256=5fa66712…a195d
$ git diff --check → exit 0 · 혼합 개행 파일 0
```

작업 B 적용 로그: `precheck OK: 86 patches / 26 files, 9 inserts, 2 rewrites` → `applied`(모든 앵커를 먼저 검증한 뒤 일괄 쓰기).
작업 A에서 앵커 1건(REV_GUIDE 줄바꿈 걸침)이 쓰기 전 거부됐고 대상 바이트 무손상 상태에서 앵커를 고쳐 재적용했다.

## 6. 알려진 한계·잔여

1. `.claude/settings.json`은 **새 Claude Code 세션부터** 적용된다. `/model`·`--model`·`ANTHROPIC_MODEL`이 설정보다 우선이므로
   세션 안에서 바꿀 수 있다 — `MODEL_MODE_POLICY` §2(b) 착수 전 실제 모델 확인이 보완한다. 조직 차원 봉쇄(`availableModels`)는
   관리자 설정 전용이라 프로젝트에서 걸 수 없다.
2. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`는 Claude Code v2.1.257+ 필요. 이 환경의 CLI 버전은 ⚠️미확인 — 새 세션에서 `/tasks`로 확인.
3. Codex 쪽은 사용자 전역 설정 + 정책으로 강제한다. 프로젝트 전용 Codex 설정 파일은 지원 여부 미확인이라 만들지 않았다.
4. 보존(미변경): `output/test2/260830/_build_print.py`, `.codex/agents/*-sol.toml`(contract가 TOML 스키마 검사), Sol 팀 문서 3종 본문,
   기존 corpus 유닛의 verify_log `type-extractor` 행.
5. contract 기준선 11건 해소는 별도 작업(WIP 형식 8 = 각 작성자·사용자, ruler 3 = two-key).
6. `docs/SESSION_HANDOFF_GUIDE.md` 1행 제목 깨짐(`# ?? …`)은 기존 결함 — 범위 밖.
7. **이 재감사 자체의 모드 예외** — `MODEL_MODE_POLICY` §2(d)는 다른 모드 모델에 감사를 넘기지 않게 하지만, 이번 Astra 재감사는
   **사용자 명시 지시**이며 대상이 문항·코퍼스 산출물이 아니라 **지침 개정**이다. 이 1건의 예외로 기록하고 정책 조문은 바꾸지 않았다.
   Astra 회신은 이 개정의 독립 감사 근거가 되며, 어떤 문항 세트의 게이트 근거로도 쓰지 않는다.

## 7. 범위 밖 변경 — 동시 작성자 관측

작업 트리에는 두 작업과 무관한 변경이 있다. 메인 루프는 이 파일들을 만들거나 고치지 않았고 이 감사의 대상이 아니다.

| 파일 | 관측 |
|---|---|
| `output/260912/260912_18_info_a_redesign_partial{.md,_answers.md,_questions.md,.novelty.tsv}` · `260912_info_ab50_redesign{.py,_check.json}` · `output/_index.md` | mtime **09-14 09:54** — 작업 B의 마지막 편집(09:49) **이후**. 다른 세션(OMX로 추정 ⚠️미확인)이 진행 중 |
| `.omx/*` · `.omo/*` · `omx-safe-session-repair.bat`·`omx-session-repair.bat`(삭제) · `omx-current-project-recovery.bat`(신설) | 작업 A 중 관측된 외부 변경 |

재감사자는 이 파일들을 판정하지 않는다. 다만 이 변경이 동결 입력(§4)을 건드렸다면 해시 불일치로 드러난다.

## 8. Astra 재감사 요청

아래 블록을 Codex/OMX(Astra)에 그대로 붙여 넣는다. 사용자에게 같은 블록이 대화창으로도 전달됐다.

```text
[Codex/OMX 지시] 260914 — 지침 개정 독립 재감사 (Astra)

<stage> 260914 지침 개정 2건(A 자잘한 확인·A4 삭제 / B 단일 모델 모드 + 사람 정제)의 독립 재감사.
  사용자 명시 지시(「astra를 통해서도 재감사 진행하게」). MODEL_MODE_POLICY §2(d)의 교차 금지에 대한
  사용자 예외 1건 — 대상은 지침 개정이며 어떤 문항·코퍼스 산출물의 게이트도 아니다.

<executor> Codex/OMX = gpt-6-astra, 깨끗한 컨텍스트, 단일 세션. 책임 지침: .claude/agents/rev-auditor.md
  (tier-2 독립 재검증 — 작성자 결론을 읽기 전에 스스로 판정). 착수 전에 런타임이 보여 주는 실제 모델을
  확인해 회신 머리말에 적는다. gpt-6-astra가 아니거나 확인할 수 없으면 착수하지 말고
  "▲ blocked — model mode violation (<관측 모델>)"로 회신한다. Sol·Luna·Terra·Claude 레인 사용 금지.
  WIP: analysis/wip/astra_260914_guideline_reaudit.md (착수·종료·실제 중단 직전에만 기록).

<inputs>
  - 종합본: analysis/guideline_audit/260914_guideline_audit.md
    먼저 §1(지시 원문)·§4(동결 입력 34파일 해시표)·§8(이 지시)만 읽는다. §2·§3·§5·§6(작성자 결론)은
    U1~U8을 스스로 판정한 뒤에 연다.
  - 동결 입력: 종합본 §4의 34파일. 기준 커밋 bccb229, 미커밋 → 변경 내용은 git diff bccb229 -- <파일>.
    먼저 34파일의 sha256(16)을 §4 표와 대조한다. 불일치 파일은 그 파일을 쓰는 판정만 ▲ blocked로 두고
    나머지는 계속한다.
  - 범위 밖: output/*, .omx/*, .omo/*, omx-*.bat (종합본 §7 — 다른 작성자 변경, 판정하지 않는다)

<units> 각 unit은 PASS | FAIL | BLOCKED 중 하나 + 증거(명령과 출력 1줄 이상).
  U1 A4·인쇄 조판 의무가 활성 규정에 남아 있지 않은가? 품질감사 A4축(서술형 채점기준)과
     전사 「인쇄 누락」 칸은 오삭제되지 않았는가?
     reproduce: grep -rnE "인쇄|A4|용지" CLAUDE.md AGENTS.md analysis/DOC_LOCATION.md docs/ITEM_DELIVERY_WORKFLOW.md .claude/agents
  U2 고정 슬라이스·슬라이스마다 WIP·60% 정지·재개 전수 재해시·게이트별 발주·「직전 실소요」·미관 스윕이
     활성 규정에서 사라졌는가? 동시에 정답·유일성·조건 충분성·해설 중간식·채점 배점합·신규성·범위·난도·
     ID 전수 대조·작성/감사 분리·two-key·append-only·HOLD·resume audit이 **삭제되지 않았는가**?
     reproduce: git diff bccb229 -- CLAUDE.md AGENTS.md .claude/agents 에서 삭제된(-) 줄 중 내용 검증 규정 여부
  U3 두 모드(opus-only/astra-only) 규정이 CLAUDE.md·AGENTS.md·README.md·REV_GUIDE.md·
     docs/ASTRA_EXECUTION_POLICY.md·에이전트 13종에 서로 모순 없이 도달했는가? 모델 대체·교차를 허용하는
     활성 문장이 남아 있는가?
     reproduce: grep -rnE "외부 Opus|external Opus|Claude Code Opus|terra|Sol" <위 파일들>
  U4 astra-only 모드에서 AGENTS.md와 docs/ASTRA_EXECUTION_POLICY.md만 보고 Astra가 실제로 실행할 수 있는가
     (역할 배정, 독립 단계 = 깨끗한 Astra 컨텍스트, 금지 모델, quota 소진 시 HOLD, 회신 절차)?
     빠진 절차나 실행 불가 지시가 있으면 FAIL.
  U5 사람 정제 전환: type-extractor가 전사·렌더·meta 작성을 하지 않고 요청서·정합성 감사만 하는가?
     감사 축(A 완비·B 전수 대조·C 유형 정보·D 누출)이 내용 결함을 잡으면서 미세 확인을 재도입하지 않는가?
     type-proposer 진입 조건, corpus/_README.md 게이트, DATA_STANDARD §5.7·§5.7-A, REV_GUIDE §5 배우 표,
     DOC_LOCATION §3-1이 서로 일치하는가?
  U6 재도입 방지 검사가 실제로 작동하는가?
     reproduce: python tools/check_assurance_contract.py → 기대 "assurance-contract: 11 failure(s)"이고
     실패 11줄이 종합본 §5 목록과 같을 것(신규 0). 검사 7·8의 문구를 git show bccb229:<파일>에 적용하면
     적중 > 0, 작업 트리에서는 0일 것(종합본 §5: HEAD 31/18·30/17·sonnet 5 → WORK 0/0/0).
     .claude/settings.json 3키와 에이전트 13종 model: opus 확인.
  U7 원칙 10 동반 갱신 누락: 개정된 정본의 「동반 갱신 목록」에 있는데 고치지 않은 파일이 있는가?
     (예: analysis/FORECAST_GUIDE.md, docs/templates/*, tools/build_corpus_unit.py 설명문, .codex/agents)
  U8 자유 발견: 위에 없는 모순·실행 불가 지시·과잉 절차(멈춤·데이터 낭비를 다시 만드는 것)·누락.

<outputs>
  - 회신: analysis/guideline_audit/260914_guideline_audit_astra.md
    머리말: 실행 모델(관측값)·읽은 파일 목록·동결 해시 대조 결과(일치 n/34).
    본문: | unit | 판정 | 증거(명령+출력) | 비고 | 표 → 결함은 체크박스 수정 제안(- [ ] 파일·위치·현재 문장·제안 문장)
    → 종합 판정 재감사 통과 | 수정 필요 | 차단 1개.
  - REV_LOG: analysis/REV_LOG.md에 1행 append(5열 — tools/textpatch.py append_row 사용, 손편집 금지).

<gate> U1~U8 모두 PASS이고 해시 일치 34/34이면 「재감사 통과」. FAIL이 하나라도 있으면 「수정 필요」.
  재현 명령을 실행할 수 없으면 그 unit은 PASS가 아니라 BLOCKED.

<constraints>
  - 쓰기는 회신 파일·REV_LOG 1행·자기 WIP만. 지침·에이전트·도구·corpus·output 파일은 고치지 않는다
    (CLAUDE.md 원칙 8 — 검토자는 남의 문서를 직접 수정하지 않는다. 수정은 체크박스 제안으로만).
  - 커밋·리셋·삭제 금지. 셸 리다이렉션으로 위 범위 밖 파일을 만들지 않는다.
  - 새 차단 요건을 만들지 않는다(REV_GUIDE §3 rule 6-b) — 동결 입력에서 실측으로 위반을 보인 것만 FAIL.
  - 자잘한 반복 확인 금지: 한 번에 전체를 보고 한 번 회신한다. quota가 소진되면 모델을 바꾸지 말고
    WIP에 reset 시각·재개 지점을 적은 뒤 "HOLD — resource exhausted".

<report> 회신 파일 경로 · 종합 판정 · FAIL/BLOCKED unit 목록 · 체크박스 제안 수 · 해시 일치 n/34.
  완료 후 복귀: Claude Code 작성 세션(opus-only)이 회신 파일을 읽고 승인된 제안만 반영한다.

이 지시문의 값이 원문과 어긋나면 지시가 아니라 실측을 따르고 그 사실을 회신하라.
```

## 9. 이력

- 260914 신설 — 사용자 지시 「전체 내용과 수정 내역을 지침 감사 폴더를 만들어서 오늘자 md 파일로 만들어줘. astra를 통해서도
  재감사 진행하게」. 폴더 `analysis/guideline_audit/` 신설·`DOC_LOCATION` §3·`README` 폴더 지도 등록. 작성: 메인 루프(Claude Code opus-5).
