# study — 상산고 고1 지필평가 문항 출제 시스템

> **260912 문항 생성·배포 절차 우선 적용:** `docs/ITEM_DELIVERY_WORKFLOW.md`. 기존 유형 기반 출제는 세트 전체 2~3라운드로 묶고, 체크포인트를 별도 승인·미세 발주 단위로 삼지 않는다. 이 문서의 일반 라운드/분할 권장보다 해당 절차가 우선한다. 내용 검증·독립성·보호 자·append-only는 유지한다.

> 3년치 기출·부교재에서 **문제 유형**을 추출·누적하고, 그 유형으로 **변형 문제**를 만들며,
> 학생 **오답**을 분석해 취약점 보강 문제를 생성한다.
> 운영 지침(페르소나·핵심 원칙·작업 흐름)은 [CLAUDE.md](CLAUDE.md). 이 README는 **데이터·문서의 뼈대 안내서**다.

## 문제·답지 찾기

현재 판본과 사용 가능 상태는 [문제 세트 기준 목록](output/_index.md)에서 확인한다.
`검토필요`는 학생 투입 승인본이 아니다. 완성본 관리 절차는 [CLAUDE.md](CLAUDE.md)의
「문제 완성본 관리」, 저장 위치는 [DOC_LOCATION](analysis/DOC_LOCATION.md) §3-1·§3-2를 따른다.

## 30초 폴더 지도

| 경로 | 무엇이 사는가 | 규칙·정본 문서 |
|------|--------------|----------------|
| `origin_data/` | 도착 원본 자료. 폴더명 = 코퍼스ID(`EX-`기출 ·`NY-`내신집 ·`SUP-`부교재 ·`PA-`수행 ·`CU-`교육과정) + `_inbox/`(신규 도착 대기) + `_archive/`(격리) | [docs/DATA_STANDARD.md](docs/DATA_STANDARD.md) §1.3 |
| `corpus/` | **코퍼스 데이터 하우스** — 유닛 구조는 바로 아래 해부도(원본 생성 답지 `generated_answer.md` 포함, DOC_LOCATION §3-1), 구조 안내는 `corpus/_README.md`, 등록 원장은 `HARVEST_LOG.tsv` | [docs/DATA_STANDARD.md](docs/DATA_STANDARD.md) §5.7·§5.7-A |
| `extracted/` | **레거시 동결**(구 정제 창고). 신규 유입 금지 | [extracted/README.md](extracted/README.md) |
| `raw/` | 보조 증거(2026 공식 정답지 스캔 4건) | [raw/README.md](raw/README.md) |
| `analysis/catalog/` | **유형 카탈로그 = 출제의 정본** + 마스터(A~F 조합 엔진) + 난이도 루브릭(Tier·DF) + 코드 등록부 | [analysis/TYPE_CATALOG.md](analysis/TYPE_CATALOG.md), [catalog/CODE_REGISTRY.md](analysis/catalog/CODE_REGISTRY.md) |
| `analysis/student/` | 학생 오답분석 서술 문서(ANL) | [analysis/student/_README.md](analysis/student/_README.md) |
| `analysis/forecast/` | 회차 출제 유형 예측 보고서 | [analysis/FORECAST_GUIDE.md](analysis/FORECAST_GUIDE.md) |
| `analysis/rev/` | 검토서(정본·시스템 대상). 회차 산출물 대상은 `output/<YYMMDD>/rev/` | [analysis/REV_GUIDE.md](analysis/REV_GUIDE.md) |
| `analysis/guideline_audit/` | 지침·서브에이전트 개정의 날짜별 종합 감사본과 재감사 회신 (260914) | analysis/DOC_LOCATION.md §3 |
| `output/<YYMMDD>/` | 회차 산출물: 문제 세트·계획서·대장. 파일명 `YYMMDD_NN_<영문snake>.md` | DATA_STANDARD §2 |
| `docs/` | 데이터 스키마(DATA_STANDARD)·문제지 양식(QUIZ_STANDARD)·과목 프롬프트 | 각 파일 |
| `student/` *(예정)* | 학생 판단 원장 TSV(ATTEMPT_LOG·MASTERY·WEAK_LEDGER) | 미착수 — output/260825/plan_3layer_architecture.md P1~P3 |
| `tools/` | 변환 스크립트(hwp2md·md2quiz·build_web) | (문서화 예정) |
| `web/` | 문항 웹 뷰어(parser·app) | (문서화 예정) |
| `.claude/agents/` | **Role definitions ×13** — `opus-only` 모드에서는 Claude Code 서브에이전트(전부 `model: opus`), `astra-only` 모드에서는 Codex/OMX가 같은 정의를 `gpt-6-astra`로 수행한다(`docs/MODEL_MODE_POLICY.md`). `type-extractor`는 260914부터 정제 요청·정합성 감사 전용(전사는 사람). | CLAUDE.md workflow table, analysis/REV_GUIDE.md §3-b |

## 2026-11-25 자료 현위치

- 유형 분석 완료 자료의 원천·이미지·공용 정답지 실물은 [정리_유형분석완료_20261125/](정리_유형분석완료_20261125/README.md)에 있다. 파일별 원래 경로·현위치·SHA256은 해당 폴더의 `파일목록.csv`를 따른다.
- `corpus/_images/<ID>/`의 완료 64유닛은 위 실물 폴더로 연결된 디렉터리 junction이다. 별도 복사본이 아니며 기존 정제본의 이미지 링크를 유지한다. 연결 경로와 실물 경로를 별개의 원천 수량으로 세지 않는다.
- `origin_data/`에는 미완료·부분 분석·참고·보관 자료가 남아 있다. 폴더의 존재만으로 분석 완료 여부를 판단하지 말고 `analysis/EXTRACTION_LOG.md`의 후속 이력을 확인한다.
- 루트의 과거 보고서 위치: [세션 보고서](output/260825/260825_03_session_report.md), [Group P 반영 보고서](output/260825/260825_04_group_p_application_report.md), [역할 정의 감사](analysis/rev/260826_03_agent_definition_audit.md).
- 정리 결과와 남은 검증 결함: [시스템 파일 정리 보고서](analysis/rev/261125_01_workspace_cleanup.md). 과거 원장·감사 문건의 경로는 당시 위치 기록이며 현위치와 다를 수 있다.

## 파일 나침반 — 각 파일의 역할 (폴더 지도의 파일 버전)

### 루트
| 파일 | 역할 |
|------|------|
| `CLAUDE.md` | **운영 헌법** — 페르소나·핵심 원칙 8개·작업 흐름표. 모든 세션이 먼저 읽음 |
| `README.md` | **나침반(이 문서)** — 폴더·파일 지도와 코드 체계 안내 |

### docs/ — 형식 표준
| 파일 | 역할 |
|------|------|
| `DATA_STANDARD.md` | **데이터 스키마 총규격** — 모든 ID·enum 코드표·TSV 원장 스키마·meta.yml·파일명 규칙 |
| `QUIZ_STANDARD.md` | 문제지 입력 양식(사용자가 문제를 넣는 틀) |
| `PROMPT_math2.md` | 공통수학2 전용 출제 프롬프트(과목 맥락 주입용) |

### analysis/ — 운영 정본
| 파일 | 역할 |
|------|------|
| `TYPE_CATALOG.md` | 유형 체계 **진입점** — 세 축 설명 + 카탈로그 색인. 여기서 시작 |
| `FORECAST_GUIDE.md` | 회차 예측 절차 — 범위 확정→유형 A~E 등급→사각지대→사후 채점 |
| `curriculum_2022.md` | **범위 가드** — 2022 개정 교육과정 대조(범위 밖 출제 차단) |
| `EXTRACTION_LOG.md` | 자료 등록 원장 — 무슨 자료를 이미 뽑았는가(중복 추출 방지) |
| `REV_GUIDE.md` / `REV_LOG.md` | 검토서 작성 규격 / 검토 반영 이력(append-only) |
| `DOC_LOCATION.md` | 어떤 문서가 어느 폴더에 살아야 하는가 |

### analysis/catalog/ — 출제의 두뇌
| 파일 | 역할 |
|------|------|
| `_README.md` | 항목 형식 기준(템플릿의 수정 기준점) |
| `CODE_REGISTRY.md` | **ID 명칭 등록부** — 접두어 총람출·F충돌 판정·신규 부여 규칙 |
| `TYPE_MASTER.md` | **조합 엔진** — 자극A×발문B×인지C×선지D×함정E×난이도F. 단원 무관 재사용 |
| `DIFFICULTY_RUBRIC.md` | 승인된 난도 기준·DF·최단 풀이 근거. §0 잠정 상태와 two-key 확인은 ITEM_DELIVERY_WORKFLOW §0 |
| `COMMON_TYPES.md` | 전 과목 관행(C-00~09: 합답형·배점 경향 등) |
| `science/math1/math2/english/english_passage_level/social/history/korean .md` | 과목별 내용 유형 DB(유형ID 항목 나열) — 파일명 = subject_code |

### 그 외
| 파일 | 역할 |
|------|------|
| `corpus/HARVEST_LOG.tsv` | 코퍼스 수확 원장 — 신규 유형·빈도·약점 근거를 유닛 단위로 기록 |
| `corpus/_README.md` | corpus 유닛 구조·검증 사료 3중 축 안내 (해부도 본가) |
| `extracted/INDEX.md` | 구(舊) 자료 색인(레거시 동결 구역의 현위치 안내) |
| `analysis/student/_README.md` | 오답분석 문서(ANL) 작성 규격 |
| `analysis/forecast/README.md` | 예측 보고서 파일명·저장 규칙 |
| `output/260825/260825_01_artifact_management_prd.md` | 산출물 관리 표준 본체(PRD) + 실행 체크박스 대장 |
| `output/260825/260825_02_origin_migration_ledger.md` | 원본 자료 이동 실측 대장 |
| `output/260825/plan_3layer_architecture.md` | 3층 아키텍처 계획(P1~P3 학생 원장 미착수) |
| `tools/*.py`, `web/*` | hwp2md·md2quiz 변환기 / 문항 웹 뷰어 (문서화 예정) |

### 상황별 최단 경로
- **문제를 만들 때**: 공통 착수 계약(ITEM_DELIVERY_WORKFLOW §0) → 유형·기출·동일 신규성 비교 목록 → 작성·검산 → 깨끗한 컨텍스트에서 맹목 풀이+품질 → 수정·영향 검사 → 사용자 확인 → 배포(REV_GUIDE §3-b)
- **새 자료가 도착했을 때**: 중복 확인 → 정제 요청(type-extractor) → 사람 정제 → 정합성 감사 → 문항별 근거·유형·추세 제안(type-proposer) → 사용자 확인 → 정본 반영. 분쟁만 별도 검토
- **검토 의견이 있을 때**: 내용 결함은 하나의 수정 목록으로 작성자 반영·영향 재검증. 분쟁이 남을 때만 t1⇄t2·arbiter; 보호 자 변경은 두 승인키 필수
- **회차 예측이 필요할 때**: FORECAST_GUIDE → `forecast-writer` 작성(A~E·사각지대) → 범위 확실도별 차등 검토(확정=t1 `forecast-reviewer` / 미확정=t1⇄t2+분쟁시 `forecast-arbiter`) → 등급표를 세트 배분에 인계



## corpus 유닛 해부도 (자세히: corpus/_README.md)

```
origin_data/<코퍼스ID>/               원본 PDF (영구 보존, 무변형)
corpus/<코퍼스ID>/                    같은 ID의 작업 정제본
  ├─ meta.yml                        등급·회차·렌더 파라미터·신뢰도 (+ answer_key → generated_answer.md)
  ├─ transcript.md                   문항 전사본 (정제 담당 사람 산출 — 260914 이전 유닛은 type-extractor)
  ├─ generated_answer.md             원본 생성 답지 1:1 풀이 (DOC_LOCATION §3-1)
  └─ verify_log.tsv                  단계별 검증 원장 — 사유+근거 페이지 인용, append-only
corpus/_images/<코퍼스ID>/pNN.png     판독 이미지 (git 추적 — 260904~, zip 중복본만 제외)
```

**검증 사료 3중 축**: 원본 → 판독 이미지 → verify_log.tsv. 어떤 주장("유형X=문항12번")이든 이 축으로 소급 검증한다.

## 데이터 흐름

```
도착 origin_data/_inbox → 등록(코퍼스ID 부여) → 정제 corpus/<ID>/(transcript·meta.yml·_images·verify_log)  [사람(+저가 AI) · 요청·감사 type-extractor]
  → 제안 output/<YYMMDD>/(유형 배정·카탈로그 갱신안·공통패턴 후보)                                          [모드 모델 · type-proposer]
  → 사용자 확인 → 메인 루프가 정본 반영 (분쟁만 t1⇄t2·arbiter; 보호 자 two-key 유지) [모드 모델]
  → 예측 forecast/ → 출제 output/(item-writer, intended_use 기록)
  → 전수 맹목 풀이 고정 → 품질 통합 → 수정·영향 검사 → 사용자 확인 → 배포 (practice/exam 공통)
  → 응시·채점 → 오답분석 analysis/student/ → 약점 원장 WK-nn(student/, 미착수) → 취약 축 재출제
```

## 회차 예측 흐름 (전용 체인 — 260825)

```
scope 확정(공지 > 과거 분할 패턴, 추정시 ⚠️ 표기) → 유형 A~E 등급·사각지대(E)
  → 보고서 analysis/forecast/<YYMMDD>_<회차코드>-<subject_code>.md        [Claude Code · forecast-writer]
  → 검토 차등: 확정 = t1 forecast-reviewer 1회 | ⚠️미확정 = t1⇄t2(forecast-auditor) ≤5R → 분쟁시 forecast-arbiter
  → 등급표를 item-writer 세트 배분에 인계 → 사후 채점은 같은 파일 말미 append-only (FORECAST_GUIDE §6)
```

## 코드 체계 한눈표 (상세: catalog/CODE_REGISTRY.md)

| 종류 | 형식 | 예 |
|------|------|-----|
| 코퍼스ID | `<자료성격>-<subject_code>-<연도><학기><M/F/Pnn>` | `EX-math2-20262M`, `SUP-math2-2026` |
| 회차코드 | `<YYYY>-<학기><M/F/Pnn>` | `2026-2M` |
| 세트ID | `SET-<subject>-<회차>-<NNN>` | `SET-math2-2026-2M-001` |
| 유형ID | `<접두어>-<번호>` (접두어는 과목·영역별로 등록됨) | `SM2-24`, `BI-02`, `한국사:F-03`(F는 스코프 필수) |
| 인지·함정·자극… | 마스터 A~F축 코드 | `C9`, `E5`, `A10` |
| 난이도 | Tier T1~T4 + 활성 특징 DF1~DF9 | `T3 / DF1·DF4` |
| 약점 | `WK-nn` (원장 표준) | `WK-01` |

## 운영 규칙 요약 (전문은 CLAUDE.md)

- **append-only**: 카테고리 항목·로그 삭제 금지, 폐기는 상태 변경.
- **검증 사료 3중 축**: 원본(origin_data) → 판독 이미지(corpus/_images) → verify_log.tsv(사유·근거 페이지 인용).
- **공통유형 승격**: 과목 카탈로그 반영은 매번, 공통유형 C-nn 신설은 교사 출제 패턴이 2과목↑/2회차↑ 반복될 때만.
- **파일명**: 모든 산출 문서 `YYMMDD_NN_<영문snake>.md`. 정본(living doc)은 한글명 유지.
- **재현성 D/G**: 결정론 계층(폴더·파일명·TSV·meta)=100% 재현, LLM 생성 내용=형식 재현+검증 계약(PRD §6.1).
- **검토 분리(원칙 8)**: 남이 쓴 문서는 직접 고치지 않는다 — 검토서+체크박스 승인 후 반영.
- **Three-tier review**: 출제·유형 분석의 분쟁 또는 명시된 별도 검토에만 t1 `rev-writer` ⇄ t2 `rev-auditor` → `rev-arbiter`를 사용한다. 일반 경로는 REV_GUIDE §3-b이며, 보호 자 two-key는 유지한다.
- **Language policy (260825)**: md content is English-first; Korean only in legacy text, proper nouns, and existing filenames.

## 현재 상태 (260825)

- ✅ 완료: 산출물 관리 표준([PRD](output/260825/260825_01_artifact_management_prd.md))·원본 마이그레이션·코드 등록부·데이터 표준 v1.1
- 🚧 진행 전: 학생 원장 TSV 계층(3층 계획 P1~P3) · 검토서 6건 판정(`analysis/rev/260825_01~06`)

## 260914 사용자 우선 지침: 단일 모델 모드 (Opus 전용 / Astra 전용)

모델 운영은 `docs/MODEL_MODE_POLICY.md`를 우선 적용한다(260910 「Astra 단독 운영」 특칙을 대체).
한 작업은 `opus-only`(Claude Code — 메인 세션과 모든 서브에이전트가 Claude Opus) 또는 `astra-only`(Codex/OMX — 모든 역할이 `gpt-6-astra`) 한 모드로만 수행한다.
두 모델을 섞거나 다른 모델(Sonnet·Haiku·Sol·Luna·Terra 등)로 대체·하향하지 않는다 — 지정 모델을 쓸 수 없으면 `HOLD — resource exhausted`, 실행 모델을 확인할 수 없으면 `▲ blocked`.
검토·감사·맹목 풀이·최종 판정도 그 모드의 모델 전용이며 Sol 참여 금지. 이 문서의 「외부」 검증은 작성 컨텍스트 밖의 **같은 모델** 깨끗한 컨텍스트를 뜻한다. 자기검산을 독립 감사로 표시하지 않는다.
1차 정제(전사)는 사람(+사람이 운용하는 저가 AI)이 한다 — AI는 정제 요청서를 내고, 돌아온 정제물의 정합성을 감사한 뒤 유형 분석만 한다.
배포 증거·작성/감사 분리·append-only·two-key는 유지한다. 모델 지침 개정은 배포 승인이 아니다.


## 세션 전환·복귀 안내
세션 유지·독립 세션·작성 세션 복귀·새 이어쓰기는 docs/SESSION_HANDOFF_GUIDE.md를 따른다. 진행 지도 뒤 Session: 행으로 목적지를 명시하고, 전환 시 실행 프롬프트와 완료 후 복귀 위치를 함께 제공한다. 중간 완료마다 이동·재승인을 요구하지 않는다.
