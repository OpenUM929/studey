---
actor: mainloop
author: 메인 루프 (Codex/OMX = gpt-6-astra)
model_mode: astra-only
task: guidance_alignment
target: CLAUDE.md / AGENTS.md / docs / analysis/REV_GUIDE.md / .claude/agents
status: blocked
updated: 2026-10-07
---

# 지침·페르소나 재감사 반영

사용자 승인: 2026-10-07 「전체 수정 작업 진행해줘」. 기존 사용자 변경과 과거 감사 이력은 보존한다.
실행: 현 세션 runtime turn_context model=gpt-6-astra, effort=low 확인. 독립 감사자가 아닌 작성 메인 루프.
발주: 남은 발주 예산을 측정할 수 없어 미발주(AGENTS.md dispatch-only gate); 일반 지침 반영은 직접 수행.
독립 판정은 대행하지 않는다. 보호 자 및 검사 코드, 다른 소유자의 WIP는 수정하지 않는다.

## 수정 계획
1. 기존 지침·역할·계약 검사 결과를 기준선으로 확보한다.
2. 작성과 감사의 입력(신규성·함정)과 난도 승인 상태를 맞춘다. 합격 기준은 임의 완화하지 않는다.
3. 유형 분석의 근거·변형 축·verify_log 계약을 복원한다.
4. 검토 흐름을 하나로 정리하고 변경 문항의 세트 영향 재검증을 명시한다.
5. 동반 문서와 모든 역할의 운영 공통을 대조하고 변경 범위 검사·기존 계약 검사를 실행한다.
6. 보호 자의 미결 승인 및 재생성기 실패는 실행 가능한 독립 판정 요청으로 분리한다.

| no | 범위 | state | 산출물 | 비고 |
|---|---|---|---|---|
| 1 | 기준선 | done | 직전 재감사 및 명령 출력 | assurance 14 failures: WIP 11 + ruler 관련 3; 자 검사 계층 4행 가정/실제 6행 |
| 2 | 비보호 지침 동기화 | done | 지침·역할 20개 | 요구 수준·비교 입력·분석 근거·영향 재검증·활성 경로 동기화 |
| 3 | 검증 및 독립 판정 요청 | blocked | analysis/rev/261007_guidance_alignment.md | 연결 대조 31건/13역할 PASS, diff-check PASS; 기존 assurance 14 failures. R1/R2 독립 판정 및 R3 소유자 확인 필요 |

작업 전환(2026-10-07): 사용자가 새 세션에서 중단된 유형 분석의 Astra 재개를 요청했다. 지침의 보호 자 미결은 유지하되, 별도 유닛인 영어 미작성분의 인계 준비로 이동한다. 기존 지침 NEXT를 완료로 바꾸지 않는다.

NEXT: analysis/rev/261007_guidance_alignment_ruling.md가 실제 도착하면 완전성·허용 반영 범위를 확인하고 R1/R2 승인분만 처리한다. 없으면 독립 판정을 추정하지 않는다. R3 WIP 6개는 소유자 또는 명시적 소유권 인계 후 실제 상태/NEXT를 확인한다. 재개 전 현재 수정 파일의 외부 변경 여부만 확인한다.
