---
title: 정보 A/B 출제 차단 — 보호 자의 계층 모집단·최소 수정 범위 판정 요청
created: 2026-09-14
requested_by: 메인 루프 (Codex/OMX)
grade: proposal
model_mode: astra-only
state: submitted
---

<target> analysis/rev/260914_01_info_ruler_decision.md
<executor> 깨끗한 Astra rev-arbiter 책임, .claude/agents/rev-arbiter.md. 시스템 코드의 수용기준·two-key 판정이며 문항 저작과 분리한다.
<touched> 이 결정 요청 신규 작성 및 소유 작성 WIP 승인 기록 추가. 보호 파일은 수정하지 않았다.
<reply> analysis/rev/260914_01_info_ruler_ruling.md; REV_GUIDE §6-d 고정 형식.
<constraints> no-commit, no-reset, no-delete. 판정만 수행. 보호 파일·문항·타인 WIP 수정 금지. 기존 세션 resume/fork 금지. 서브에이전트/교차모델 발주 금지.

## 사용자 첫 번째 키
사용자는 보호 검증기를 독립 판정에 따라 수정하는 절차 승인 질문에 2026-09-14 「부탁해」라고 답했다.
이는 절차 승인이다. 임의로 4를6으로 바꾸거나 2026 자료를 제외하는 승인이 아니다. 독립 판정 없이 변경 금지.

<document>
보호 입력 3파일 (생성 직전 bytes/sha256 실측):
- analysis/catalog/DIFFICULTY_RUBRIC.md: bytes=20921, sha256=07dab5d38c8da48a22ca01d2f4c2b75d71fdd421a6da5ad3fcdd1a3b81b1ad99
- tools/measure_score_bands.py: bytes=21969, sha256=0cf91284e2c1f7b1be4d94a09d641996614d65fa88fdf8444b9f9daa3958fe24
- tools/regen_rubric_values.py: bytes=21129, sha256=259bbfdfc3a6520efd7c2cf21c0d90ca1b24101e23db0d347300d9794a0ba975

명령: python tools/regen_rubric_values.py
exit=1
```
���� 4�� ����: [('F-2024', '226', '226', '100.0'), ('F-2025', '260', '245', '94.2'), ('F-2026', '95', '94', '98.9'), ('M-2024', '243', '242', '99.6'), ('M-2025', '253', '227', '89.7'), ('M-2026', '71', '67', '94.4')]

```
검출력 시험·잔차 판정 전 파싱에서 중단된다. 이 출력만으로 난도 기준 자체의 타당성은 판정할 수 없다.
</document>

<rounds>
작성자 발견 사항을 직접 제출한다. 별도 tier-1/tier-2 검토는 미실행이며 합의나 통과를 추정하지 않는다.
이 결여가 구속 판정에 영향을 주면 정확한 조항과 필요한 증거를 명시하되, 가능한 독립 재측정·최소수정 폐쇄 검토는 한 번에 완료한다.
문항 작성 50개를 이 판정의 모집단으로 삼지 않는다. 이 작업은 보호 시스템 코드의 별도 단일 단위이다.
</rounds>

<open_questions>
1. 현행 승인된 모집단은 무엇이며 실제 계층 출력과 4행 전제 중 어떤 계약이 어긋나는가? 관련 정본·기존 판정과 원본 측정 결과를 직접 확인하라.
2. 보호 기준을 약화하지 않는 최소 수정은 무엇인가? 연도 확장, 중복·누락, ALL 합계, fold, 리터럴 잔차, 도구정체성, 검출력 회귀를 함께 검토하라. 단순 4→6 우회 금지.
3. 승인 가능한 수정 파일·정확한 변경 범위·실행 책임·재동결 원장 및 기존 판정 무효화 범위는? 사용자 키와 합쳐 실행 레인에 허용되는 반영 지시를 명시하라.
4. 실행 가능한 명령+기대 출력+경고0줄+기대 카운트와 알려진 실패 fixture를 제시하라. 미승인 변경 없이 후보의 폐쇄성을 검증할 수 없다면 그 한계를 밝히고 판정을 낮춰라.
</open_questions>

## Staffing / dispatch gate
- objective/unit: 보호 검증기 모집단 불일치 단일 결정 요청 전체. 보호 파일3개; 문항 풀이·전사0개.
- density/defect: 직접 실행 실패 stdout 위 첨부. 선행 파싱 후 단계는 미측정. 연관 정본과 과거 판정은 직접 읽는다.
- allowed inputs: 이 요청, AGENTS.md, CLAUDE.md, docs/DATA_STANDARD.md, docs/MODEL_MODE_POLICY.md, docs/SESSION_HANDOFF_GUIDE.md, analysis/REV_GUIDE.md, 위 보호3파일, tools/check_assurance_contract.py, 측정기가 읽는 corpus의 기존 transcript/meta/verify_log, 관련 승인 카탈로그·과거 ruler 판정·REV_LOG. 필요한 관련 파일은 실제 읽은 경로를 기록한다.
- forbidden inputs: 정보 문항 문제지·답지·해설·작성 소스·자기검산 JSON·작성 WIP 및 작성 세션 대화/rollout. 세션의 모델 확인용 자기 turn_context만 예외로 읽어 모델·depth 확인한다.
- exclusive writes: analysis/rev/260914_01_info_ruler_ruling.md; analysis/wip/rev-arbiter_260914_info_ruler.md; analysis/REV_LOG.md의 판정 행 하나(단독 순차). 그 외 영구 파일 변경 금지. 가상 문자열/임시 메모리의 후보 시험은 가능하지만 실제 ruler와 검사 통과를 대체하지 않는다.
- lane: gpt-6-astra / high / rev-arbiter 책임. 시작 시 실제 host 모델·depth 확인; 다른 모델/미확인시 blocked. 역할 이름은 모델 정체성이 아니다.
- workload/concurrency: 독립 판정1건, 최대 동시1. 예상 출력8k tokens 이하, 실측/추론 포함 총80k tokens 이내 계획; quota 환산 보장은 아니다. 20분 작업 후 미완이면 정확한 WIP NEXT 저장, 단순 시간만으로 완결 판정 금지.
- measured dispatch budget (host token_count):
```json
{
  "timestamp": "2026-09-14T12:06:01.131Z",
  "ordinal": 1201,
  "type": "event_msg",
  "payload": {
    "type": "token_count",
    "info": {
      "total_token_usage": {
        "input_tokens": 16611528,
        "cached_input_tokens": 15666176,
        "cache_write_input_tokens": 0,
        "output_tokens": 161004,
        "reasoning_output_tokens": 66356,
        "total_tokens": 16772532
      },
      "last_token_usage": {
        "input_tokens": 69181,
        "cached_input_tokens": 62336,
        "cache_write_input_tokens": 0,
        "output_tokens": 187,
        "reasoning_output_tokens": 39,
        "total_tokens": 69368
      },
      "model_context_window": 258400
    },
    "rate_limits": {
      "limit_id": "codex",
      "limit_name": null,
      "primary": {
        "used_percent": 66.0,
        "window_minutes": 300,
        "resets_at": 1789402986
      },
      "secondary": {
        "used_percent": 89.0,
        "window_minutes": 10080,
        "resets_at": 1789817276
      },
      "credits": {
        "has_credits": false,
        "unlimited": false,
        "balance": "0"
      },
      "individual_limit": null,
      "spend_control_reached": null,
      "plan_type": "plus",
      "rate_limit_reached_type": null
    }
  }
}
```
- dispatch decision: 현재 primary85%/weekly95% 미만, exhaustion 표시 없음으로 단일 제한 판정 실행 허용. 관측 reset 전 리밋 발생시 재시도·하향·fan-out 금지.
- validation: 독립 모델/컨텍스트 증거, 실제 읽은 입력 해시, 전수 모집단 폐쇄 k/N과 잔차, 재현 명령/exit/stdout/warnings; §6-d 판정 표7열. 실행 안 한 시험은 PASS 금지.
- stop/resume: 이 단일 판정 전체 완료 또는 실제 자원/권한 차단. 반환 후 작성 세션 01a09d46-92a7-7b02-be59-45627fa277a3에서 회신을 읽고 승인분만 반영. 전체 문항 배포는 미완료.
<output_format> REV_GUIDE §6-d: frontmatter, §0 판정 요약표(unit|verdict|grade|evidence|measured|closure|note), §1 독립 재검증, §2 unit별 판정, §3 follow-up, §4 open units, history.
