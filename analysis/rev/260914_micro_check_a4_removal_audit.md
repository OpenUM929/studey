# 지침·서브에이전트 정리 감사 — A4 용지 맞춤·자잘한 확인 제거 (260914)

author: 메인 루프 (Claude Code, claude-opus-5) — 사용자 직접 지시로 편집
grade: self-check(작성자) — **독립 감사 아님**. 서브에이전트 발주는 사용자 명시 지시가 없어 하지 않았다(CLAUDE.md 규격 ⑥).
근거 지시: 「너무 쓸데 없이 자잘하게 작업을 진행하면서 멈춘다거나, 불필요한 작업을 진행하면서 데이터를 다 낭비해. 그래서 A4용지 맞추는 기능과 자잘하게 확인하는 부분을 제외했어 … 지침과 서브에이전트에서 삭제해줘. 각 단계별로 감사가 필요해」

## 삭제 기준 (무엇을 지우고 무엇을 남겼나)

| 구분 | 내용 |
|---|---|
| **삭제** | A4 용지 맞춤·인쇄 조판 사본 생성·대조 / 고정 크기 슬라이스(≤10문항·≤10쪽·≤5등급)와 슬라이스마다 WIP 행 기록 / 컨텍스트 잔량 60% 정지 / 재개 시 변하지 않은 입력 전수 재해시·quota 재조회 / 배포 게이트마다 스냅숏 전체 갱신·게이트별(1~2개) 발주 / 발주 전 「직전 동종 작업 실소요」 실측(기록 없으면 늘 「부족」) / 미관 서식 스윕(AUTHORING_GUIDE 1-B #5 정답 볼드 일관성, #7 연속 `---`) |
| **유지** | 정답·유일성·조건 충분성·해설 중간식·채점기준 배점합·신규성(N축)·범위·난도 / 원본 N = 산출물 M 전수 ID 대조 / 작성·감사 분리, two-key, append-only / quota 실제 소진 시 `HOLD — resource exhausted`(재시도 fan-out·busy-wait 금지) / `resume audit`(단, 「NEXT + 손댈 파일 변경 여부」 1회 확인으로 축소) / 발주 전 잔여 2값(remaining context, 관측 reset) / 1-B #4 표 헤더 구분행(렌더 기능), #6 E코드 표기(Tier 근거) / 품질감사 A4축(서술형 채점 기준 — 용지 A4 아님) |
| **범위 밖(미변경)** | `output/test2/260830/_build_print.py` 등 과거 산출물(보존), `.codex/agents/*.toml`(구 Sol 보관본), 두-키 자 3종(`REV_GUIDE` §5) |

## 1단계 — 인벤토리·기준선

- A4 기능 실체: `output/test2/260830/_build_print.py`(과거 산출물)뿐. 규정 쪽 잔재 4곳 — `CLAUDE.md` L172, `DOC_LOCATION.md` L47·L48, `set-release-manager.md` G8.
- 미세 확인: 슬라이스/60%/resume audit 문구 141건 / 20파일(grep count). 13개 에이전트 전부에 동일 템플릿.
- 기준선 게이트: `python tools/check_assurance_contract.py` → **exit 1, 11 failures** (WIP 형식 8 · ruler gate 3). 260912 기록(`analysis/rev/260912_item_workflow_audit.md` 실행 검증)과 동일 — 본 작업 무관.
- 대상 파일 개행: 22개 CRLF, `docs/CODEX_TEAM_ASSURANCE_GUIDE.md`만 LF, BOM 0 → 편집은 `tools/textpatch.py`(원칙 12-b).
- 동시 작성자 관측: 작업 중 `.omx/*`·`omx-*.bat`(2건 삭제, 1건 신규)이 외부에서 바뀜. 본 작업 대상과 겹치지 않음 — 손대지 않음.

**감사 1**: 기준선 확보 ✅ · 삭제/유지 경계 확정 ✅ · 동시 작성자 비중첩 ✅

## 2단계 — A4·인쇄 삭제

변경: `CLAUDE.md`(인쇄 사본 대조 의무 → 폐지 문장), `DOC_LOCATION.md` §3-1(인쇄용 HTML 사본 행·「인쇄·배포용」→「배포용」, 이력 1행), `set-release-manager.md` G8(「인쇄되는 자리」→「본문에 실제로 들어가는 자리」), `ITEM_DELIVERY_WORKFLOW.md` §2(폐지 명시).

```
$ grep -nE "인쇄|A4|test2|용지" <규정 파일 전체>
CLAUDE.md:146            인쇄 누락(전사 칸)          → A4 무관, 유지
CLAUDE.md:172            폐지 문장                   → 의도
DOC_LOCATION.md:48·83    폐지 문장·이력              → 의도
DOC_LOCATION.md:62       구 인쇄물 보존(이력 보존)    → 원칙 3, 유지
ITEM_DELIVERY:21         폐지 문장                   → 의도
item-quality-auditor:122 A4 서술형 채점 기준(축 이름) → 유지
$ git diff --check → exit 0      개행: 4파일 CRLF 유지, LF-only 0
```

**감사 2**: 활성 A4/인쇄 의무 잔여 **0** ✅ · 오삭제(품질축 A4·전사 「인쇄 누락」) 0 ✅

## 3단계 — 자잘한 확인 삭제

- 에이전트 13종: 「Runtime protocol」·「Continuity」 절을 「한 번에 수행 · WIP는 착수/종료/실제 중단 직전만 · 60% 정지 없음 · quota 소진 시 HOLD · resume audit 1회 가벼운 확인」으로 교체. 에이전트 고유 문장(relay receipt, rev-writer 회람 작성 규칙, type-extractor 자산 문장, item-writer `<task>` 고유성, solve-back 판정 인라인·유일 예외)은 보존.
- `set-release-manager.md`: 2-A 예산표(①②③)·게이트별 스냅숏·게이트별 발주 삭제, 6-A 갱신 시점 「착수·반영 시·종료」, `prior_run_cost` 필드 삭제, §5 체크리스트 2행→1행, §6 60% 규정 교체. **배포 재개 특칙(세 원장 일치 확인)은 유지**.
- `CLAUDE.md` 규격 ②(미세 분할 폐지)·⑤(60% 정지 폐지, resume audit 축소)·⑥(b) ③ 폐지·(c)2 「큰 단위 2~3개 분할」, 흐름표 배포 행.
- `AGENTS.md`: 문항 작업은 세트 단위(파일럿→웨이브는 신규 정제·실험 한정), 필드 누락 BLOCKED → 리더가 채움, 발주 대안 (2) 큰 단위, 60%·재개 문단 교체.
- `REV_GUIDE.md` 2곳, `analysis/wip/_README.md`, `AUTHORING_GUIDE.md` 1-B #5·#7 취소선 폐지(행 보존)+이력, `item-writer` 규칙 7, `CODEX_TEAM`·`GLOBAL` 가이드, `ITEM_DELIVERY` §2 폐지 목록.
- 실패·복구 1건: `REV_GUIDE` 앵커가 줄바꿈을 걸쳐 textpatch가 **쓰기 전 거부**(대상 바이트 무손상) → 앵커 수정 후 나머지 일괄 재적용.

```
$ grep -nE "After EACH slice|60% or less|60% 이하|≤10 items|≤10 pages|≤5 grades|게이트 하나가 끝날 때마다|1~2개 단위로 쪼개|prior_run_cost|bounded slices|slice checkpoint|per slice" <규정 파일 전체>
CLAUDE.md:280      「종전 60% 이하 규정」 폐지 설명 → 의도
REV_GUIDE.md:455   「not per slice — 260914」     → 의도
에이전트 13종: HOLD — resource exhausted 13/13, resume audit 13/13, 260914 개정 표기 13/13
혼합 개행 파일 0 / 23 · git diff --check exit 0
```

**감사 3**: 활성 미세 확인 규정 잔여 **0** ✅ · 계약 필수 표식 13/13 유지 ✅ · 내용 검증 규정 무변경 ✅(N/V/A축·coverage gate·1-C-1 7면·G0~G8 본문 diff 없음)

## 4단계 — 동반 갱신·게이트 (원칙 10·11·12-d)

- `tools/check_assurance_contract.py`(REV_GUIDE §5 two-key 목록 밖 — 동반 갱신 대상): CLAUDE.md 표식 `remaining context is 60% or less` → `미세 분할 폐지`, GLOBAL 표식 → `remaining-context percentage`, **검사 7 신설**(폐지 문구 9종이 규정 19파일에 재등장하면 FAIL).
- 전역 Codex 지침: `sync_global_continuity_guidance.py --install` → `~/.codex/AGENTS.md` 갱신, 백업 `AGENTS.md.20260914-092416.bak`.

```
$ python tools/check_assurance_contract.py        → exit 1, 11 failure(s)  (기준선과 동일 11건, 신규 0)
$ 검출력: 폐지 문구 9종 × 규정 19파일
    HEAD(개정 전) 29 hits / 18 files  → 검사 7이 옛 규정을 잡는다
    작업 트리     0 hits               → 현 규정 통과
$ python tools/textpatch.py --self-test           → seeded=10 undetected=0
  ([WARN] 1줄은 혼합 개행 fixture의 의도적 음성 사례 — 운영 경고 아님)
$ sync_global_continuity_guidance.py --check      → OUT-OF-SYNC(exit 1) → --install → --check PASS sha256=5fa66712…a195d
$ git diff --stat → 23 files, +321 / −305
```

**감사 4**: 신규 실패 0 ✅ · 재도입 방지 검출력 실증(29→0) ✅ · 전역 지침 동기화 ✅
⚠️ contract 게이트 자체는 기준선의 무관 11건 때문에 여전히 exit 1 — 이것을 PASS로 적지 않는다. 11건 해소는 별도 작업(WIP 형식 8 = 사용자/각 작성자, ruler 3 = two-key).

## 잔여

1. 독립 감사 미실시 — 원하면 깨끗한 컨텍스트에서 이 문서와 `git diff`만 입력으로 1회 검토 가능.
2. `output/test2/260830/_build_print.py` 과거 산출물은 보존(재생성 금지만 명시). 삭제를 원하면 사용자 결정.
3. `.codex/agents/*.toml` 4종(구 Sol, 보관본)은 옛 슬라이스 문구를 가짐 — 현재 미사용·계약 검사 대상이라 미변경.
