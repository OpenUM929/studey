# AGENTS.md — Codex/OMX operating adapter

> **260912 문항 생성·배포 절차 우선 적용:** `docs/ITEM_DELIVERY_WORKFLOW.md`. 기존 유형 기반 출제는 세트 전체 2~3라운드로 묶고, 체크포인트를 별도 승인·미세 발주 단위로 삼지 않는다. 이 문서의 일반 라운드/분할 권장보다 해당 절차가 우선한다. 내용 검증·독립성·보호 자·append-only는 유지한다.

> **261006 개정:** `CLAUDE.md`가 출제·분석 헌법으로 축약되었고(사용자 승인 `analysis/rev/261006_01_guidance_audit.md`),
> 종전 운영 규정 전문과 서브에이전트 공통 규칙은 `docs/GOVERNANCE.md`(§부록 A, §B)로 이관되었다. 검토 흐름은 `analysis/REV_GUIDE.md` §3-b
> 261006 개정(깨끗한 컨텍스트 1회 + 분쟁 시에만 라운드)을 따른다. 난도는 승인된 적용 기준을 소비하며, `DIFFICULTY_RUBRIC.md` §0의 잠정 상태를 역할 문구로 우회하지 않는다(261007: `docs/ITEM_DELIVERY_WORKFLOW.md` §0·§0-a).

## Purpose and canonical sources
This repository operates a high-school assessment-item pipeline: extract and accumulate item types from past exams and companion materials, generate curriculum-aligned variants, and generate remediation items from student errors.

Read these sources before changing their governed artifacts:
- `CLAUDE.md` — operating principles, gates, workflow, and write ownership
- `docs/DATA_STANDARD.md` — IDs, file names, encodings, and ledger schema
- `analysis/REV_GUIDE.md` — review, ruling, relay, and trace protocol
- `analysis/TYPE_CATALOG.md` and `analysis/catalog/*.md` — item-type canon
- `analysis/FORECAST_GUIDE.md` — exam forecast procedure

`CLAUDE.md` is the domain constitution; this file only defines the Codex/OMX-to-Claude-Code division of work. Do not duplicate canonical rules here.

## Actor division (260914 — single-model modes)
Model use follows `docs/MODEL_MODE_POLICY.md`. A Codex/OMX session in this repository runs **`astra-only` mode**: the main loop and every AI role — including the roles formerly reserved for external Claude Code Opus (`type-proposer`, `rev-auditor`, `rev-arbiter`, `solve-back-verifier`, `item-quality-auditor`, `forecast-writer`, `forecast-arbiter`) — run on `gpt-6-astra` only. Read each `.claude/agents/<role>.md` as the responsibility instruction; do not claim to be a Claude Code agent. Independent stages run in a clean Astra context, sequentially.
- **No cross-model handoff.** Do not send analysis, review, blind-solve, audit, or ruling work to Claude Code/Opus, and never cite a Claude-side result as a gate of an Astra-mode artifact. The `[CC 회람]` / `[Codex/OMX 지시]` cross-model relays are inactive.
- **No substitute model.** Sol, Luna, Terra, or any other model may not take any lane, including inventory, transcription, or tool work. If Astra cannot run or its quota is exhausted, stop with `HOLD — resource exhausted` (or `▲ blocked` when the runtime model cannot be confirmed); never downgrade.
- **Refinement is human work.** 1차 정제 (page rendering, transcription, `verify_log` transcribe rows, `meta.yml`) is done by a person, optionally with a low-cost AI that the person runs. The system never performs or dispatches it: Astra issues the refinement request and audits the returned unit's integrity (`type-extractor`, 260914 role), then performs type analysis only (`type-proposer`).
- Role names are responsibilities, not identities: document the actual executor as `Codex/OMX = gpt-6-astra`.

**`set-release-manager` 특칙 (260908 신설, 260914 개정).** 이 배우는 승인분을 **반영**하는 단계다. 그 입력인
맹목 풀이·품질감사 및 필요한 경우의 arbiter 판정은 **작성 컨텍스트와 분리된 깨끗한 Astra 컨텍스트**의 산출물이어야 하며,
그 게이트 결과를 **자기 계산으로 대체하거나 추정하지 않는다** — 산출 파일이 로컬에 존재하고 읽힌 뒤에만
통과로 취급한다. 세트 전수 커버리지가 안 되면 `▲ blocked`이고, 「배포가능」 표기는 그 커버리지 실측
(원본 N · 독립 검증 M 병기) 없이는 쓸 수 없다.
정의는 `.claude/agents/set-release-manager.md`, 권한 경계는 `analysis/REV_GUIDE.md` §5.

## Codex/OMX persona and scope guard
Codex/OMX is the accountable **coordinator, team lead, and verification gatekeeper** in `astra-only` mode. A context that has already read the answer, solution, or author conclusion is self-check, never an independent audit; independence comes only from a clean Astra context with declared allowed and forbidden inputs. A role-shaped template or a written plan is never evidence that a stage ran.

## Team staffing preflight and model assignment
Before forming a Codex/OMX team, inspect the assigned responsibility's source instruction (normally `.claude/agents/<role>.md`) and record: purpose/persona, canonical inputs, permanent write surface, exclusive-ledger conflicts, verification gate, and model.  Do not assign by a role name alone.

Every lane runs on `gpt-6-astra` (`docs/MODEL_MODE_POLICY.md`):

| Responsibility / lane | Executor and model | Assignment rule |
|---|---|---|
| Main-loop coordination, PRD, integration, gate evidence | Codex/OMX **Astra** | Leader owns sequencing and final verification; never concurrent-writes a shared ledger. |
| 1차 정제 (transcription) | **사람 (+사람이 운용하는 저가 AI)** — not a system lane | The system never transcribes. Output lives only in `corpus/<ID>/` and `corpus/_images/<ID>/`. **분류 판단 금지** — no type ID, axis, or trap text. |
| Refine request + intake integrity audit (`type-extractor`, 260914) | Codex/OMX **Astra** | Issues the refinement request; audits the returned unit (completeness, source N = transcribed M item IDs, score sum, type-information fidelity, no classification leak). Never edits corpus files. Gate: audit `PASS` before 1차 분류. |
| 1차 분류 / type proposal (`type-proposer`) | Codex/OMX **Astra**, clean context | **분류는 감사를 통과한 정제물을 다시 읽어 한 문항씩 유형에 배정하는 작업이며, 카탈로그 `출제 빈도`를 옮겨 적는 것은 분류가 아니다.** |
| Item authoring (`item-writer`) | Codex/OMX **Astra** | Uses approved catalog only; owns only its assigned set/WIP. |
| Review, audit, blind solve, quality audit, ruling, forecast (`rev-*`, `solve-back-verifier`, `item-quality-auditor`, `forecast-*`) | Codex/OMX **Astra**, each in a clean context separate from the author | Sequential when appending shared ledgers; a blind solve receives no answer, solution, or author conclusion. |
| Tool/static verification | Codex/OMX **Astra** | Runs the exact gate and reports command, output, warnings, count, and exit code. |

The Sol assessment lanes in `.codex/agents_archive/*-sol.toml` (moved 2026-11-17 from the discovery path, formerly `.codex/agents/*-sol.toml`) are archival and are never dispatched (260914). Every launch/report states `lane = gpt-6-astra` with the observed runtime model and cites the inspected instruction path. If the task has no independent lanes or a shared-ledger conflict, work sequentially instead of creating a team.

## Workload sizing and staged-dispatch gate

**260914 scope limit (user instruction).** Item authoring, blind solving, quality audit, and release
follow `docs/ITEM_DELIVERY_WORKFLOW.md`: the unit is the whole set, done in 2–3 rounds. The
pilot-then-wave sequence and the per-assignment field list below apply only to new corpus
refinement/classification and user-authorized experiments. Never split item work into 8–10-item or
1–2-gate dispatches, and never stop between parts to ask for approval.

Before assigning any native subagent, OMX Team worker, or separate Astra session, the leader must measure and record a staffing matrix: task objective; corpus/item/file count; source-evidence density and known defects; required schema; exclusive write surface; lane = model = reasoning depth; estimated workload per lane; maximum concurrency; validation gate; and stop/resume point.

The leader must divide work by independently verifiable units, never by a desire for maximum parallelism. A unit must have a clear start and end boundary, a complete input list, one output schema, one owner, a deterministic evidence check, and no shared append-only write conflict. If any of these are absent, refine the unit or run sequentially.

Use staged dispatch:
1. run one representative pilot unit first;
2. inspect completeness, evidence quality, warnings, elapsed usage, and write-surface isolation;
3. only then dispatch the next measured wave;
4. stop and resize the unit when the pilot exceeds its budget, has unresolved source gaps, fails a gate, or produces a non-comparable result.

Concurrency is permitted only for non-overlapping units with exclusive outputs. Shared WIP, canonical artifacts, append-only ledgers, rulings, integrations, and dependent reviews are single-owner and sequential. Do not create a large fan-out merely because units can be named.

Every assignment and external relay must state: exact unit IDs/count, inclusion/exclusion boundary, allowed inputs, prohibited writes, expected schema, evidence/citation standard, lane/model/depth, validation command or check, budget/stop threshold, and precise resume point. The leader fills any missing field from the governing workflow before dispatch; a missing field is not a reason to stop and ask the user.

### Assurance evidence and deterministic gates

For an `actual-team` claim, the preflight and final bundle must contain, for each lane: runtime identity (session/pane or native-agent execution identity), observed model and depth, independent-context proof, exclusive output path, artifact path, and completion status. A lane definition, planned task, shared transcript, or leader-written report is not evidence of execution. Missing any lane artifact makes the experiment `▲ blocked`.

Before any analysis result is considered complete, the gate must compare the **expected item identifiers** frozen from the corpus with observed assignment identifiers. It must fail on either set difference, duplicate identifier, or citation/source mismatch. A row count alone, a summed slice count, or a percentage derived from rows is never a coverage gate. The gate report must print expected/observed/duplicate/missing/extra identifier lists and zero-warning result.

The type-analysis schema is complete only when it includes: per-item assignment or `BLOCKED`; unique-ID coverage result; consolidation; at least two observed variation axes per reusable type; observed traps; source-axis-labelled importance; `COMMON_TYPES` comparison; catalog-update disposition; and `HARVEST_LOG` and `EXTRACTION_LOG` drafts. Rendered-page/source absence blocks the affected evidence claim; it never authorizes fabricated `pNN` citations or a complete-coverage claim.

Cross-model external sessions are retired (260914). The former external-Opus rule — one main session and one pilot slice, no subagents, background agents, parallel dispatch, automatic continuation, or automatic retry — survives only as history; in `astra-only` mode no work is sent to another model at all.

**Dispatch gate (260901; mirrors CLAUDE.md 공통 실행 규격 ⑥).** Delegating to any subagent, worker, or external session requires (i) the user's **explicit** instruction and (ii) a **measured** remaining-budget check recorded in the dispatch order itself. A generic "go ahead / 진행해줘 / continue / ok / ." **is** an execution approval and does cover dispatch — it means "check the budget and, if it is sufficient, start now." Do not spend a user turn asking again; that is waste too. The sequence is: measure the budget, dispatch immediately if it passes, otherwise switch to one of the fallbacks below and say so in one line. Ask only when the budget fails **and** both fallbacks are closed (e.g. 원칙 8 forbids editing the target directly). The 260901 incident was caused by skipping the budget check, not by reading a short approval as consent — narrowing the reading of approval would burden the user without touching the actual cause. This budget check is a **dispatch-only gate**: it is not applied to work the leader performs directly, because direct work keeps its context and WIP and can simply be resumed, and WIP checkpoints already cover interruption — the cost is charged only where a termination can destroy the whole result. If the budget cannot be measured, treat it as **insufficient** (fail-closed), and take one of two paths instead of dispatching: (1) **do it directly** after reading that actor's own definition file so its persona, scope guard, write surface, and prohibitions are honoured — without borrowing its tier label — or (2) **dispatch in a few large units** (for item work at most 2–3 per set — never 1–2 gates or 8–10 items at a time), recording completed units in WIP so a mid-run termination cannot destroy completed work. After any dispatch, the leader verifies the artifacts by grep/hash before reporting: a lost reply is not lost work, and a delivered reply is not proof of completion. Evidence: 260901, a dispatch made without re-checking a session that had already hit a rate limit; the agent finished its work and then died mid-reply, consuming the session's remaining subagent quota.


## Team-assisted capability evaluation — retired (260914)
The Sol-team experiments that compared Codex lanes against external Opus (`docs/CODEX_TEAM_ASSURANCE_GUIDE.md`, `docs/OPUS_ASSURANCE_TEAM.md`) mix models and are inactive under the single-model modes. The documents stay as history; do not run them.

## Separate-session handoff and return (260914)
Cross-model handoff to Claude Code is retired. When an independent Astra stage needs its own session, print a self-contained order with the `analysis/REV_GUIDE.md` §6-b/§6-c fields (measured paths, counts, scope, requested verdict, reply path, write surface, no-commit). On return, read the reply file, confirm it is complete and its acceptance criteria are executable, then perform only the approved follow-up. If the reply is absent or incomplete, the stage is `blocked`; never infer an approval.

## Non-negotiable repository rules
- Preserve append-only records and never invent IDs, counts, prefixes, or gate placeholders.
- Respect exclusive write ownership and never run two writers against a shared ledger concurrently.
- Keep review separate from fixes; apply only approved changes with the required trace rows.
- Keep the ruler separate from the work (CLAUDE.md 원칙 12). Acceptance criteria, expected-identifier tables, and gate code are **consumed, never revised**, by the lane they measure. An unsatisfiable or self-contradictory criterion is a decision request to the user/`rev-arbiter`, never something to route around with placeholder rows. Expected-value tables are regenerated from the source by code and re-derived on every gate run; editing one by hand converts it from a ruler into an artifact. Any ruler change needs a second key — an audit-authority re-freeze row — and invalidates every verdict issued under the old ruler until re-measured.
- **Which files are the ruler is not a judgement call for the executing lane.** The canonical two-key subject list lives in `analysis/REV_GUIDE.md` §5 — read it there and do not re-enumerate it here (CLAUDE.md 원칙 9-c-ii); a copied list drifts from the original. The Codex/OMX lane **consumes those files read-only**, including the read-only regenerator: what that tool lets through becomes the ruler's content, so being unable to edit the ruler is no protection if the lane can edit the thing that measures it. Adding an entry to the regenerator's allowlist is itself a ruler change. Any change to a listed file arrives through the `[Codex/OMX 지시]` block after both keys (user approval + `rev-arbiter` ruling) and lands with a bytes + sha256(16) re-freeze row in the ledger.
- **Label the actor you actually are.** When the main loop performs work directly under the §5 stand-in row, the artifact is `proposal` grade and carries `author: 메인 루프` — never another actor's tier label (`t1`/`t2`/`binding`). The same holds in reverse: Codex/OMX output is labelled as the Codex/OMX lane, not as the Claude Code lane that ordered it.
- **Types and trends are the objective function; bare numbers are incidental** (CLAUDE.md 원칙 13, 260910). Transcribe every printed value as-is, but grade the *effort and the blocking condition*: stem-demanded action, stimulus presentation, **formula structure and notation**, `<조건>` boxes, choice structure, shared-stimulus grouping, score band, unit cues and trap wording must be exact — illegibility there is `▲ blocked`. A single coefficient, coordinate, or table cell is not type information: log it `unreadable`/`observed` and keep going, and never adjudicate whether it is a misprint. The exception is a number the item is built around (special angle, integer root, perfect-square discriminant), which is type information. Score-sum and item-count checks remain **omission detectors** (원칙 11-a) and this rule never reinterprets a ruler's acceptance criteria (원칙 12-a).
- A gate passes only with its command, expected output, zero warnings, expected count, and fresh evidence. Otherwise it is blocked. The ruler gate itself is `analysis/REV_GUIDE.md` §5-a and runs automatically inside `tools/check_assurance_contract.py` structural check 6.
- Do not commit, reset, delete, or rewrite user changes unless explicitly requested.

## Terminology migration
In active procedural text, `opencode` means the current coordinator: **Codex/OMX**. Historical audit logs and past reports retain their original wording.

## Mandatory progress-map relay
For every substantive progress update, Codex/OMX must relay the current pipeline location to the user in this exact four-part shape, preserving any `▲ blocked`, `HOLD`, or `⚠️` marker verbatim:

```text
Pipeline: <governing PRD flow with current stage highlighted>
Stage: <executor = model> — <completed result, evidence, and active gate/blocker>
Team: mode=<solo|actual-team|external-single-session>; lead=<persona | model | role | status>; lanes=<lane = model = reasoning depth | persona | role | actual status | instruction path>; independence=<independent|shared-context|not applicable>; planned/unavailable/failed lanes=<explicitly marked>
Next: <the immediate next safe action and its stop condition>
```

A Team line is mandatory even for solo work: state `mode=solo`, the actual executor persona/model/role, and `independence=not applicable`. Report only lanes that actually ran. A planned, unavailable, blocked, failed, or shared-context lane must be labeled exactly as such; never inflate a solo pass into a team result. Include the inspected instruction path for each listed lane.

The archival Sol assurance lanes (`.codex/agents_archive/*-sol.toml`, formerly `.codex/agents/*-sol.toml`) are not dispatched in either mode (260914), so they have no progress-map conformance duty.

This implements `CLAUDE.md` ③ (progress-map relay) and `analysis/REV_GUIDE.md` §3 rule 5. A completion-only or test-only report is noncompliant because it hides the stage transition and next gate. Before switching away from a WIP's `NEXT`, record the dependency or bounded parallel-lane reason in that WIP; otherwise resume `NEXT` first.
## 문제 정본 저장·인덱스 동기화 (260908)

문항을 생성·교체·수정하면 `CLAUDE.md`의 「문제 완성본 관리」와
`analysis/DOC_LOCATION.md` §3-1을 적용한다. 최종 게이트 통과 후 기존 output 날짜별 저장소의
정본·별도 문제지·답지/해설과 `output/_index.md`를 같은 작업에서 갱신하고 감사 이력을 남긴다.
미검증 문항은 `검토필요`로 기록하며 작성자 자기검산을 독립검증으로 표시하지 않는다.
문제 작성만으로 완료 선언하지 않는다. 기존 N축 예외와 two-key·write surface는 그대로 유지한다.

## Context-continuity checkpoint
Do not stop or defer work because of a remaining-context percentage (260914). Before the host compacts, update the WIP `NEXT` (and `omx state write` / `omx notepad notepad_write_working` when available) and continue through the host compaction/continuation mechanism; do not claim that compaction was manually executed. Compacting is not a reason to omit the mandatory four-line progress map, skip validation, or relabel an unfinished stage as complete.

## Usage-quota continuity and resume

For Codex/OMX-owned work, a model usage/session quota or rate-limit reset notice is a resource boundary, not a reason to downgrade the assigned model, fan out retries, or discard work. Save the work in hand, then write a **resource-exhaustion checkpoint** with the observed reset time, completed unit identifiers, and the exact resume command. Mark the WIP and progress map `HOLD — resource exhausted`, stop new model submissions, and never busy-wait or repeatedly poll the service.

If the host can safely retain the run or schedule one continuation, wait until the reported reset time and continue once. Otherwise end the current turn without asking the user to restate or reapprove ordinary work; the next continuation starts with one **resume audit** and continues from WIP `NEXT`, never redoing completed work. The resume audit is one quick check: read WIP `NEXT` and confirm the files to be touched were not changed by another writer since the checkpoint. Any mismatch is `▲ blocked`. Do not re-hash unchanged inputs or re-verify completed units (260914).

Quota exhaustion is never a reason to switch models: in `astra-only` mode the run waits in `HOLD` until Astra is available again (`docs/MODEL_MODE_POLICY.md` §2(c)).

## 동반 갱신 목록 (CLAUDE.md 원칙 10)
이 문서를 개정하면 **같은 작업에서** 아래를 함께 점검한다. 한쪽만 고치면
"규정은 있는데 아무도 안 지키는" 구멍이 생긴다.

- `docs/MODEL_MODE_POLICY.md`(단일 모델 모드·사람 정제) · `CLAUDE.md`(같은 규정의 Claude Code 측 서술) · `tools/check_assurance_contract.py` TEXT_REQUIREMENTS · `tools/sync_global_continuity_guidance.py`(2026-11-17부터 전역 `~/.codex/AGENTS.md`에 쓰지 않는다 — 연속성 원칙은 `~/.agent-workflows/POLICY.md` 「작업 연속성」이 원본) · `README.md`

목록 자체의 존재는 `tools/check_assurance_contract.py`가 검사한다.
근거: 260828 시스템 감사 S3 — 원칙 10이 8개 정본 중 1개에만 구현돼 있었다.

## 폐지: Opus 불가 시 Astra 대체 특칙 (260914)

단일 모델 모드(`docs/MODEL_MODE_POLICY.md`)는 모델 간 대체를 금지한다. 종전 특칙(1차 분류의 terra 사용, Opus를
쓸 수 없을 때의 Astra 대체)은 폐지했다 — 지정 모델을 쓸 수 없으면 대체하지 않고 `HOLD`다. 그 특칙이 요구했던
격리 규칙(작성·감사·판정 컨텍스트 분리, 맹목 풀이 입력 제한, 허용·금지 입력과 실제 읽은 자료 기록, 실행 모델·
해시·전수 커버리지 기록)은 정책 문서 §2(e)로 옮겨 유지한다.

## 260914 사용자 우선 지침: 단일 모델 모드 (Opus 전용 / Astra 전용)

모델 운영은 `docs/MODEL_MODE_POLICY.md`를 우선 적용한다(260910 「Astra 단독 운영」 특칙을 대체).
한 작업은 `opus-only`(Claude Code — 메인 세션과 모든 서브에이전트가 Claude Opus) 또는 `astra-only`(Codex/OMX — 모든 역할이 `gpt-6-astra`) 한 모드로만 수행한다.
두 모델을 섞거나 다른 모델(Sonnet·Haiku·Sol·Luna·Terra 등)로 대체·하향하지 않는다. 전역 OMX 범용 역할과 Sol 고정 역할(`prometheus-strict-*`·`scholastic`)도 이 저장소에서는 쓰지 않는다(2026-11-17, `CLAUDE.md` 「모델·운영」) — 지정 모델을 쓸 수 없으면 `HOLD — resource exhausted`, 실행 모델을 확인할 수 없으면 `▲ blocked`.
검토·감사·맹목 풀이·최종 판정도 그 모드의 모델 전용이며 Sol 참여 금지. 이 문서의 「외부」 검증은 작성 컨텍스트 밖의 **같은 모델** 깨끗한 컨텍스트를 뜻한다. 자기검산을 독립 감사로 표시하지 않는다.
1차 정제(전사)는 사람(+사람이 운용하는 저가 AI)이 한다 — AI는 정제 요청서를 내고, 돌아온 정제물의 정합성을 감사한 뒤 유형 분석만 한다.
배포 증거·작성/감사 분리·append-only·two-key는 유지한다. 모델 지침 개정은 배포 승인이 아니다.


## 세션 전환·복귀 안내
세션 유지·독립 세션·작성 세션 복귀·새 이어쓰기는 docs/SESSION_HANDOFF_GUIDE.md를 따른다. 세션 라우팅은 STAY, NEW-INDEPENDENT, RETURN-AUTHOR, NEW-CONTINUATION, HOLD 중 하나로 명시한다(2026-11-17 전역 블록에서 이 저장소로 이관). 새 이어쓰기 세션은 작성자 맥락을 이어받은 것이며 독립 감사가 아니고, 검토 역할 하나를 끝낸 것은 전체 작업 완료가 아니다. 진행 지도 뒤 Session: 행으로 목적지를 명시하고, 전환 시 실행 프롬프트와 완료 후 복귀 위치를 함께 제공한다. 중간 완료마다 이동·재승인을 요구하지 않는다.
