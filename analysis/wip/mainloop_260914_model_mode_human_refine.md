---
actor: mainloop
task: model_mode_human_refine
target: docs/MODEL_MODE_POLICY.md(신설) · .claude/settings.json(신설) · CLAUDE.md · AGENTS.md · README.md · REV_GUIDE · DATA_STANDARD · corpus/_README · DOC_LOCATION · AUTHORING_GUIDE §2 · ASTRA/ITEM_DELIVERY/SESSION_HANDOFF · Sol 팀 문서 3종 배너 · .claude/agents/*.md(13) · check_assurance_contract.py
status: done
model_mode: opus-only
updated: 260914
---

사용자 지시(260914): Opus 전용·Astra 전용 두 모드를 각각 그 모델로만 강제. 1차 정제는 사람(+저가 AI) — AI는 정제 요청·정합성 감사·유형 분석만.
작성자: 메인 루프(Claude Code, claude-opus-5). 감사 라벨: self-check(작성자).

| no | 범위 | state | 산출물 | 비고 |
|----|------|-------|--------|------|
| 1 | 정책 신설 + 강제 설정 | done | docs/MODEL_MODE_POLICY.md · .claude/settings.json | 공식 문서로 FORCE 변수 확인 |
| 2 | 지침·에이전트 일괄 개정 | done | 86 patches / 26 files, 9 inserts, 2 rewrites | 사전검증 통과 후 적용 |
| 3 | contract 검사 8 + 검증 | done | analysis/rev/260914_model_mode_human_refine_audit.md | 신규 실패 0, 검출력 HEAD 30+5 → 0 |

산출물: 감사서 · REV_LOG 260914 행

NEXT: 없음(완료). 선택 — 독립 감사 1회, 새 세션에서 `/model`·`/tasks`로 opus 고정 확인(사용자 지시 시)
