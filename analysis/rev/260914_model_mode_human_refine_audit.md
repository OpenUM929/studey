# 단일 모델 모드 + 사람 정제 전환 감사 (260914)

author: 메인 루프 (Claude Code, claude-opus-5) — 사용자 직접 지시로 편집
grade: self-check(작성자) — **독립 감사 아님**. 서브에이전트 발주 없음(CLAUDE.md 규격 ⑥ — 명시 지시 없음).
model_mode: opus-only (실행 모델 claude-opus-5 — 시스템 모델 ID로 확인)
근거 지시: 「오퍼스만으로 제작할 경우, omx의 astra로만 제작할 경우를 수정해줘. 각각 해당 모델로만 사용하도록
강제해줘. 그리고 1단계의 정제는 사람과 저렴한 AI가 담당할거야 … 너는 해당 데이터의 정합성을 감사하고 이를
기반으로 유형 분석만 진행할거야. 지침과 서브에이전트를 수정해줘」

## 1. 결정 사항

| 항목 | 결정 |
|---|---|
| 정본 | `docs/MODEL_MODE_POLICY.md` 신설 — 두 모드, 강제 규칙 (a)~(f), 사람 정제 §3, 정제 요청서 §4, 정합성 감사 §5, 폐지 목록 §6 |
| `opus-only` 강제 | `.claude/settings.json` 신설(`model: opus`, `CLAUDE_CODE_SUBAGENT_MODEL=opus`, `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` — 공식 문서 code.claude.com/docs/en/sub-agents 「Run every subagent on one model」 확인) + 에이전트 13종 `model: opus`(sonnet 5종 전환) |
| `astra-only` 강제 | `AGENTS.md` 역할 분담·배정표를 전 레인 `gpt-6-astra`로 재작성, Sol·Luna·Terra 금지, `.codex/agents/*-sol.toml` 발주 금지. 사용자 전역 `~/.codex/config.toml` `model = "gpt-6-astra"` 실측(5행) |
| 대체·교차 | 모델 대체·하향 금지(불가 시 `HOLD`), 한 산출물은 한 모드 안에서 완결, 교차 회람(`[CC 회람]`·`[Codex/OMX 지시]`) 비활성 |
| 폐지 | AGENTS.md 「Opus 불가 시 Astra 대체 특칙」(terra 포함), 「Astra 팀장·Sol 보조」 대안, AUTHORING_GUIDE §2 하이브리드 모델 표, Sol 팀 문서 3종(배너로 비활성) |
| 1차 정제 | 사람(+사람이 운용하는 저가 AI). 시스템 AI는 정제하지 않음. verify_log actor `refiner-human`·`refiner-ai` 신설 |
| `type-extractor` | 이름 유지(원장 actor 값 보존), 역할을 **정제 요청서 발행 + 정합성 감사**로 전면 재작성. corpus 파일 쓰기 금지. 판정 `PASS` / `PASS(BLOCKED n)` / `RETURN` |
| `type-proposer` | 감사 `PASS` 이후에만 착수, 감사 재수행 금지, 분류 중 발견한 유형 정보 결함은 해당 문항 `BLOCKED` + 사람에게 수정 요청 |
| 정제 요청·감사서 위치 | `analysis/refine/<YYMMDD>_<ID>_{request,intake_audit}.md` — `DOC_LOCATION` §3-1 등록 |

## 2. 변경 파일

신설 3: `docs/MODEL_MODE_POLICY.md` · `.claude/settings.json` · 이 감사서.
개정(도구 `tools/textpatch.py` + 개행 보존 재작성, 전 앵커 사전검증 후 일괄 적용):
`CLAUDE.md`(원칙 1·흐름표 2행·규격 ①·⑤·동반 목록·260914 절) · `AGENTS.md`(역할 분담·페르소나·배정표·재개·대체 특칙 폐지·교차 회람 비활성) ·
`README.md` · `analysis/REV_GUIDE.md`(§0·§3 도식·§3-b·§5 배우 표·§6-b·§6-c·이력) · `docs/DATA_STANDARD.md`(§5.7 Writer·§5.7-A actor) ·
`corpus/_README.md`(정제 게이트 담당 사람·4단계 감사·이력) · `analysis/DOC_LOCATION.md`(§1 WIP 슬라이스 잔재·§3-1 행·이력) ·
`analysis/catalog/AUTHORING_GUIDE.md` §2 · `docs/ASTRA_EXECUTION_POLICY.md`(Astra 모드 세부로 재작성) · `docs/ITEM_DELIVERY_WORKFLOW.md` ·
`docs/SESSION_HANDOFF_GUIDE.md` · Sol 팀 문서 3종(비활성 배너) · `.claude/agents/*.md` 13종 · `tools/check_assurance_contract.py`.

## 3. 게이트 증거

```
$ python mode_step.py
precheck OK: 86 patches / 26 files, 9 inserts, 2 rewrites
applied

$ python tools/check_assurance_contract.py            → exit 1, 11 failure(s)
  WIP 형식 8 + ruler gate 3 — 260914 직전 기준선과 같은 11건, 신규 0 (PASS 아님)

$ 검사 8 검출력 (폐지 문구 7종 × 규정 20파일 + 에이전트 model 줄)
  HEAD  retired-needle hits=30 files=17 | agents on sonnet=5   → 검사 8이 옛 규정을 잡는다
  WORK  retired-needle hits=0  files=0  | agents on sonnet=0   → 현 규정 통과

$ grep -n "^model:" .claude/agents/*.md | grep -vc "model: opus"   → 0
$ git diff --check → exit 0 · 혼합 개행 파일 0
```

잔여 문구 전수 grep(`외부 Opus|external Opus|Claude Code Opus|Sol|transcrib|type-extractor…전사`): 남은 적중은 전부 의도 —
새 260914 절(금지 모델 열거), 정책 문서의 폐지 목록, REV_GUIDE 과거 이력(587행), CLAUDE.md ①-c 역사 서술(바로 위에 비활성 배너),
사람 정제 행·type-extractor의 「You do not transcribe」.

**감사 결과**: 모델 강제 장치 2중(설정 + 정의) ✅ · 대체·교차 규정 폐지 잔여 0 ✅ · 정제 담당 전환 반영 ✅ · 신규 게이트 실패 0 ✅
⚠️ contract 게이트는 무관 기준선 11건으로 여전히 exit 1.

## 4. 한계·잔여

1. `.claude/settings.json`은 **새 Claude Code 세션부터** 적용된다. `/model`·`--model`·`ANTHROPIC_MODEL`은 설정보다 우선하므로
   세션 안에서 바꿀 수 있다 — 정책 §2(b) 착수 전 실제 모델 확인이 이를 막는다. 조직 차원의 완전 봉쇄(`availableModels`)는
   관리자 설정 전용이라 프로젝트에서 걸 수 없다.
2. `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`는 Claude Code v2.1.257+ 필요(공식 문서). 이 환경의 CLI 버전은 ⚠️미확인.
3. Codex 쪽은 사용자 전역 설정 + 정책으로 강제한다. 프로젝트 전용 Codex 설정 파일은 지원 여부 미확인이라 만들지 않았다.
4. Sol 팀 문서 3종·`.codex/agents/*-sol.toml`은 비활성 배너만 달고 본문은 이력으로 보존(contract가 TOML 스키마를 검사).
5. 기존 corpus 유닛의 verify_log `type-extractor` 행은 과거 AI 전사 기록으로 보존(append-only).
6. `docs/SESSION_HANDOFF_GUIDE.md` 1행 제목 깨짐(`# ?? …`)은 기존 결함 — 범위 밖, 미변경.
7. 독립 감사 미실시 — 원하면 깨끗한 컨텍스트에서 이 문서와 `git diff`만 입력으로 1회 검토.
