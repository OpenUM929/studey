# Opus-assurance Codex team

> **260914 비활성:** 이 Sol 팀 문서는 Codex Sol 레인과 외부 Opus를 섞는 실험이라 단일 모델 모드
> (`docs/MODEL_MODE_POLICY.md`)에서는 실행하지 않는다. 이력으로만 보존한다.

## Objective

Maximize the reliability of a Codex/OMX advisory result through real high-depth Sol separation of duties. This team is designed to challenge an external Opus result constructively; it does not assert that a Sol team replaces or exceeds Opus.

## Required lanes

| Lane | Native definition | Model / depth | Authority | Exclusive output |
|---|---|---|---|---|
| author | `.codex/agents/assessment-author-sol.toml` | Sol / runtime-recorded high | substantive bounded draft | author draft only |
| evidence auditor | `.codex/agents/assessment-evidence-auditor-sol.toml` | Sol / runtime-recorded high | source and traceability audit | audit report only |
| adversarial critic | `.codex/agents/assessment-adversarial-critic-sol.toml` | Sol / runtime-recorded high | defect discovery and challenge | critique report only |
| gatekeeper | `.codex/agents/assessment-gatekeeper-sol.toml` | Sol / runtime-recorded high | advisory readiness verdict | gate report and relay fields only |

The author cannot audit or gate its own work. Auditor and critic use separate contexts and report independently. Each lane must retain runtime evidence (identity, observed model/depth, exclusive output path, and produced artifact path). The gatekeeper does not repair work. If the runtime cannot actually run all lanes, this is `BLOCKED`, not a reduced solo experiment.

## Execution contract

1. Freeze a user-approved small slice, hashes, item count, exact schema, and output directory.
2. The author completes the full schema—not an abstention-only baseline.
3. The auditor independently verifies source evidence before seeing the author draft.
4. The critic independently challenges the author and audit after its own source sample and independent context proof.
5. The gatekeeper runs deterministic checks. It compares expected item identifiers from the frozen corpus to observed assignments; No row-count-only, percentage-only, or slice-total-only coverage result can pass. It issues only `READY-FOR-EXTERNAL-EVALUATION`, `REVISE`, or `BLOCKED`.
6. Only a ready team package is sent to external Opus for advisory evaluation.

## External-use protection

External Opus comparison defaults to one main session, one active slice, no subagent dispatch, explicit usage stop threshold, and no automatic retry. Higher concurrency requires explicit user approval for that run.

## Continuity boundary

Codex assurance lanes stop before a new slice when remaining context is 60% or less. On Codex quota exhaustion they write only to their assigned exclusive checkpoint/output path, report `HOLD — resource exhausted`, and return control without model downgrade, replacement fan-out, automatic retry, or busy-wait. The leader resumes only after a `resume audit` verifies fresh quota, frozen hashes, artifact hashes, runtime identities, exclusive ownership, no conflicting writer, and exact WIP `NEXT`. External Opus is never covered by this automatic-resume path; its one-session/one-pilot/no-automatic-continuation rule remains absolute.

## Output bundle for Opus

Each ready experiment contains only these immutable advisory artifacts:

1. `input_snapshot.json`
2. `author/<task>_draft.md`
3. `audit/<task>_evidence_audit.md`
4. `critic/<task>_adversarial_review.md`
5. `gate/<task>_gate_report.md`
6. `external/<task>_opus_evaluation_relay.md`

No bundle may modify canonicals, ledgers, corpus, official verify logs, rulings, or release state.

## Type-analysis completeness

For a type-analysis experiment, the immutable author bundle must show per-item assignment or `BLOCKED`, expected item identifiers, observed identifiers, duplicates/missing/extra result, source citations, consolidation, two or more observed variation axes per reusable type, observed traps, source-axis-labelled importance, `COMMON_TYPES` comparison, catalog disposition, and `HARVEST_LOG`/`EXTRACTION_LOG` drafts. Missing rendered evidence blocks the affected claim; it is never a reason to invent a page citation.

## 260914 사용자 우선 지침: 단일 모델 모드 (Opus 전용 / Astra 전용)

모델 운영은 `docs/MODEL_MODE_POLICY.md`를 우선 적용한다(260910 「Astra 단독 운영」 특칙을 대체).
한 작업은 `opus-only`(Claude Code — 메인 세션과 모든 서브에이전트가 Claude Opus) 또는 `astra-only`(Codex/OMX — 모든 역할이 `gpt-6-astra`) 한 모드로만 수행한다.
두 모델을 섞거나 다른 모델(Sonnet·Haiku·Sol·Luna·Terra 등)로 대체·하향하지 않는다 — 지정 모델을 쓸 수 없으면 `HOLD — resource exhausted`, 실행 모델을 확인할 수 없으면 `▲ blocked`.
검토·감사·맹목 풀이·최종 판정도 그 모드의 모델 전용이며 Sol 참여 금지. 이 문서의 「외부」 검증은 작성 컨텍스트 밖의 **같은 모델** 깨끗한 컨텍스트를 뜻한다. 자기검산을 독립 감사로 표시하지 않는다.
1차 정제(전사)는 사람(+사람이 운용하는 저가 AI)이 한다 — AI는 정제 요청서를 내고, 돌아온 정제물의 정합성을 감사한 뒤 유형 분석만 한다.
배포 증거·작성/감사 분리·append-only·two-key는 유지한다. 모델 지침 개정은 배포 승인이 아니다.
