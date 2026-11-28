# 문서위치 표준 — 자료·정본·산출물·검토 저장 규칙 (260825 확립)

> **배경**: 카탈로그 검토서가 `output/<회차>/rev/`에 들어가는 등 산출물 폴더와 정본 검토가 뒤섞인 사건(260825)을 계기로,
> 모든 문서의 **생성 위치를 사전에 고정**하는 표준이다. 새 문서를 만들기 전 이 표에서 자기 위치를 찾는다.
> 규칙 충돌 시 본 문서 > 관행. 본 문서 개정은 체크박스 승인 절차를 거친다.

## 1. 5계층 분류

| 계층 | 위치 | 담는 것 | 성격 |
|------|------|---------|------|
| **자료** | `origin_data/` · `raw/` · `extracted/` | 원본 PDF/HWP와 그 변환물 | 읽기 전용에 가까움. 분석·출제의 증거 |
| **정본** | `analysis/` | 카탈로그·지침·로그 등 **반복 참조되는 운영 문서** | append-only 원칙 적용. 수정은 승인 후 |
| **산출물** | `output/<YYMMDD>/` | 납품물 — 문제 세트·모의고사 등 **회차 단위 생성물** | 세션마다 새로 만들어지는 결과물 |
| **검토** | 아래 §2 — 산출물 검토와 정본 검토가 **갈라진다** | 검토서(rev) | 수정 불간섭 원칙(원칙 8)의 수송 통로 |
| **작업 상태(WIP)** | `analysis/wip/<actor>_<YYMMDD>_<task>.md` | 서브에이전트·메인 루프 체크포인트(착수·종료·실제 중단 직전에만 기록) — 중단 후 재개용 (CLAUDE.md 「서브에이전트 공통 실행 규격」 ②) | 휘발성·배타 소유. done 후 삭제는 사용자만 |

## 2. 검토서(rev) 이원화 — 핵심 규칙

| 검토 대상 | 검토서 위치 | 예시 |
|-----------|------------|------|
| **회차 산출물** (`output/<YYMMDD>/*.md` 문제집) | `output/<YYMMDD>/rev/` | 모의40 문제집 오류 지적(260822 선례) |
| **그 외 전부** — 카탈로그(`analysis/catalog/*`)·지침(`*_지침.md`)·시스템(`web/`·`tools/`)·태그 배관·표준 문서 | `analysis/rev/` | 카탈로그 검산(260825_02~05), 웹 뷰어 결함(260825_01) |

- **판별 한 줄**: *검토 대상 파일이 `output/` 안에 있으면 그 회차 폴더의 rev/, 밖이면 무조건 `analysis/rev/`.*
- 두 홈 모두 동일 규격 적용: [`REV_GUIDE.md`](REV_GUIDE.md) 구조(frontmatter→document→context→findings→questions→proposed_fixes→output_format→이력),
  파일명 `YYMMDD_NN_NAME.md`, **각 홈마다 `HISTORY.md` 진입점**(정적 등록부)과
  **`_index.md` 핸드오프 대장**(라운드 상태 — REV_GUIDE §1 표준 양식, 260825 신설) 유지.
- 순번(NN)은 홈별로 독립 채번한다(output/260825/rev/의 01과 analysis/rev/의 01은 서로 무관).
- 회신(reply)도 같은 홈에 둔다.

## 3. 분석 보고서 위치

| 종류 | 위치 | 비고 |
|------|------|------|
| 회차 출제 유형 예측(A~E 등급표) | `analysis/forecast/` | [`FORECAST_GUIDE.md`](FORECAST_GUIDE.md) §5 규정 — 폴더 신설(260825) |
| 학생 오답·취약점 분석 | `analysis/student/` | 기존 관행 |
| 원본 처리·추출 기록 | `analysis/EXTRACTION_LOG.md` | append-only 정본 |
| 폴더·문서 구조 자체의 규칙 | `analysis/DOC_LOCATION.md` (이 파일) | 개정은 승인제 |
| **지침·서브에이전트 개정 종합 감사** (260914 신설) | `analysis/guideline_audit/` | 날짜별 종합본 `YYMMDD_guideline_audit.md` + 재감사 회신 `YYMMDD_guideline_audit_<모델>.md`. 개별 검토서는 종전대로 `analysis/rev/`(§2) |

## 3-1. 생성 파일 매핑 — 원본 풀이(생성 답지) 위치 (260901 신설)

> **원칙**: 저장소의 **모든 생성 파일은 이 문서에서 위치를 찾을 수 있어야** 한다. 새 생성물을 만들기 전 이 절에서 자기 홈을 확인한다.

| 생성물 | 정식 위치 | 사본/작업 위치 | 추적 수단 |
|--------|-----------|---------------|-----------|
| **1차 정제물(전사)** — PDF/HWP/DOC → 이미지 → md | `corpus/<코퍼스ID>/transcript.md` + `corpus/_images/<코퍼스ID>/pNN.png` + `corpus/<코퍼스ID>/verify_log.tsv` + `meta.yml` 4필드(`transcribed_at/render_dpi/render_tool/confidence`) | `origin_data/<ID>/`에 HWP/DOC PDF화본 병치(원본 훼손 금지) | `corpus/_README.md` 1차 정제 게이트, `DATA_STANDARD §5.7` 게이트 |
| **정제 요청서·정합성 감사서** (260914) | `analysis/refine/<YYMMDD>_<코퍼스ID>_request.md` · `analysis/refine/<YYMMDD>_<코퍼스ID>_intake_audit.md` | 대화창 출력본(요청서 — 사용자가 정제 담당에게 전달) | `corpus/_README.md` 1차 정제 게이트 4단계 · `docs/MODEL_MODE_POLICY.md` §4~§5 |
| **원본 생성 답지(1차 풀이)** — `SUP-math2-2026` 등 부교재·기출 원문 1:1 풀이 | `corpus/<코퍼스ID>/generated_answer.md` (예: `corpus/SUP-math2-2026/generated_answer.md`) — `meta.yml`의 `answer_key`가 이 파일을 가리킨다 | `output/<YYMMDD>/` 산출물 사본(배포용) — 파일명 `YYMMDD_NN_<corpusID>_ans.md` | `EXTRACTION_LOG.md` 비고 + `corpus/HARVEST_LOG.tsv` note + `meta.yml:answer_key` |
| **변형 세트(모의고사) 문제·해설** | `output/<YYMMDD>/<YYMMDD>_NN_<subject>_<영문snake>.md` (A4 인쇄 조판 HTML은 260914 폐지 — 기존 `output/test2/` 파일은 과거 산출물로 보존만 한다) | — | `DOC_LOCATION` §2 산출물 클래스 |

- **1차 정제물은 분류의 전제 조건**이다 — `transcript.md`(도표 문항은 이미지 링크 포함) + `_images/pNN.png`(HWP/DOC는 PDF화 후 렌더) + `verify_log.tsv` transcribe 행 + `meta.yml` 4필드가 모두 채워져야 분류(PROPOSE) 진입 가능. 미충족 시 `▲ blocked`. 이후 모든 분류·검토·사실 검증은 **정제물로 수행**하고 원본 재열람은 3중 축 소급 증거로만 한정한다 — HWP 수식 유실은 `verify_log.tsv`에 `unreadable`로 기록.
- 원본 생성 답지는 **코퍼스 유닛에 귀속**되므로 `corpus/<ID>/`를 정식으로 한다 — 원문이 `origin_data/<ID>/`에 영구 보존되는 것과 짝을 이룬다. `output/` 사본은 배포·검토용이며 정식이 아니다.
- `corpus/<ID>/generated_answer.md`를 만들 때 같은 커밋에서 `meta.yml:answer_key`를 `generated_answer.md`로 갱신하고, `HARVEST_LOG.tsv`에 `note`를 append한다.
- 이 절이 **생성 파일 매핑의 정본**이다. 새 종류의 생성물을 도입하면 이 표에 행을 먼저 추가한다.

### 3-2. 문제 완성본 기준 목록 (260908 사용자 요청)

완성 문제의 기존 홈은 §3-1의 `output/<YYMMDD>/`이며 별도 경쟁 정본 폴더를 만들지 않는다.
`output/_index.md`는 현재 사용 가능한 승인 판본과 검토 대기 판본을 구분하는 기준 목록이다.
문항은 기존 세트ID와 세트 내 번호의 쌍으로 식별한다(새 ID 체계 도입 아님).
등록 정보: 유형, 통합본·문제지·답지/해설 직접 경로, `정본/검토필요/폐기`, 변경 구분,
검증 근거, 갱신일, 예외 규칙. `정본`은 기존 release 게이트를 통과한 경우에만 쓴다.
검토용 분리본은 파일명·머리말에 검토용과 미투입을 표시한다. 원본 이력과 구 인쇄물은 보존하되
현행 index에서 과거판임을 식별한다. 정본 변경 시 답·해설·index·감사 기록을 동반 갱신한다.

## 4. 명명·참조 규칙

- 검토서 파일명: `YYMMDD_NN_NAME.md` (NAME 영문 스네이크). 보고서도 같은 스타일 권장: `<YYMMDD>_<주제>.md`
- 문서 간 링크는 **이동 후에도 깨지지 않게** 상대경로 기준으로 쓰고, 정본에서 검토서를 인용할 때는
  REV_LOG 링크만 사용한다(직접 경로 하드코딩 금지 — 이동 대응 비용 최소화).
- 검토서 이동 시: 행 삭제 없이 REV_LOG에 **새 행으로 이동 기록**을 추가하고, 기존 행의 링크 href만 갱신한다.

## 5. 마이그레이션 기록 (append-only)

| 날짜 | 대상 | 조치 |
|------|------|------|
| 260825 | `output/260825/rev/260825_01_tag_pipeline_mismatch.md` (웹 시스템 검토) | → `analysis/rev/` 로 이동 |
| 260825 | `output/260825/rev/260825_02~05_catalog_*.md` (카탈로그 검토 4건) | → `analysis/rev/` 로 이동 |
| 260825 | `output/260825/rev/HISTORY.md` | `analysis/rev/HISTORY.md` 로 흡수 통합 후 원본 폴더 소멸 |
| 260825 | `output/260822/rev/*` (모의40 산출물 검토) | **이동하지 않음** — 대상이 output 산출물이라 현위치가 올바름 |
| 260908 | `output/260907/260907_02_math2_{25,40}_{questions,answers}_review.md` (문제지·답지 파생본 4건) | → 각 세트 폴더로 이동 + `_review` 접미어 제거. `260829_02_math2_comprehensive_25_{questions,answers}.md` · `260822_01_math2_mock40_{questions,answers}.md`. **사유**: 외부 재게이트 통과로 검토용 분리본 → 학생 배포본이 되었는데 §3-2가 완성본 홈을 세트 자신의 `output/<YYMMDD>/`로 정하고 있고, 파일명이 「검토용」인데 머리말이 「배포 가능」인 상태는 그 자체가 모순이었다. 생성 회차(260907)가 아니라 **세트 회차**가 홈이다. 동반 갱신: `output/_index.md` 링크 65행, 이행 보고서 산출물 목록(취소선+새 경로), manifest에 `_STALE_260908` 경고, `260907_02_math2_package.py`에 재실행 금지 헤더 |

## 이력
- 260914 §3 — `analysis/guideline_audit/`(지침 개정 날짜별 종합 감사본·교차 재감사 회신) 신설. 사용자 지시: 「지침 감사 폴더를 만들어서 오늘자 md 파일로」.
- 260914 §3-1 — `analysis/refine/`(정제 요청서·정합성 감사서) 행 신설, §1 WIP 설명의 「슬라이스」 잔재 정리. 사용자 지시: 1차 정제는 사람이 하고 AI는 요청·감사·유형 분석만.
- 260914 §3-1 — 변형 세트의 A4 인쇄 조판 HTML 사본(`output/test2/<YYMMDD>/`) 폐지, 생성 답지 사본 용도에서 「인쇄」 삭제. 사용자 지시: A4 용지 맞춤 기능 제외.
- 260901 §3-1 2차 개정 — 1차 정제물(HWP/DOC PDF화→이미지→md) 행 추가, 1차 정제 게이트(정제물 완성 전 분류 진입 금지·원본 재열람 방지) 명문화. 사용자 지시: "hwp, doc 문서일 경우 pdf화 과정" 및 "1차 정제와 분류 분리·원본 재열람 방지".
- 260901 §3-1 신설 — 모든 생성 파일 매핑 원칙 명문화(사용자 지시: "모든 생성 파일에 대한 매핑을 우리는 가지고 있어야"). 원본 생성 답지의 정식 홈을 `corpus/<ID>/generated_answer.md`로 고정, `meta.yml:answer_key`·`HARVEST_LOG` 추적 규정.
- 260825 신설. 계기: 사용자 지적 — 카탈로그 검토서가 output 회차 폴더에 저장됨. 정본·시스템 검토의 홈으로
  `analysis/rev/` 확립, 산출물 검토(`output/<YYMMDD>/rev/`)와 이원화. Shrimp Task Manager MCP 등록으로
  향후 세션 태스크 보드 병행 예정(데이터: `.shrimp/`, gitignore 처리).

## 동반 갱신 목록 (CLAUDE.md 원칙 10)
이 문서를 개정하면 **같은 작업에서** 아래를 함께 점검한다. 한쪽만 고치면
"규정은 있는데 아무도 안 지키는" 구멍이 생긴다.

- `analysis/REV_GUIDE.md` §1(위치·명명) · `docs/DATA_STANDARD.md` §1.5·§5.7(정답지·answer_key) · `README.md` 폴더 지도 · `corpus/_README.md` · `.claude/agents/rev-writer.md` · `rev-auditor.md` · `forecast-reviewer.md` · `CLAUDE.md` 원칙 8 · `tools/check_assurance_contract.py` TEXT_REQUIREMENTS

목록 자체의 존재는 `tools/check_assurance_contract.py`가 검사한다.
근거: 260828 시스템 감사 S3 — 원칙 10이 8개 정본 중 1개에만 구현돼 있었다.
