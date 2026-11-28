# EX-info-20252F 1차 분류 — provenance-first (25문항, transcript 기반)

> **ID**: EX-info-20252F | **원천**: `origin_data/2025_2학기_1학년_기말/2025_2학기_기말_1학년_정보_고사원안.hwp` (HWP — `origin_data` 영구 보존)
> **1차 정제**: `corpus/EX-info-20252F/transcript.md` sha `fe07ad3` 360행 25문항(선택형 18+단답형 7) + `meta.yml` items:25 confidence:high + `verify_log.tsv` + `_images` bindata 1건(HWP) — pNN 0장 정상
> **방법**: transcript 문면 한 문항씩 재독해 — 카탈로그 빈도 미참조, `analysis/catalog/info.md` 정의와 1:1 대조 후 배정. **근원 추적 최우선**: 모든 행은 `transcript.md:줄번호`+`verify_log`로 역추적.
> **카탈로그**: `analysis/catalog/info.md` IN-01~26 (2025-2M 기출 + 수업 학습지 2종 기반). 범위 불일치 문항은 `GAP → 신규 제안 후보`로 명시(강제 배정 금지).
> **상태**: 제안 문서(PROVISIONAL). 승인 전까지 HARVEST_LOG/카탈로그 미반영.
> **작성**: 메인 루프 직접 수행 2026-11-28 (사용자 지시 「이번 문제 유형을 잘 정리해줘」. `type-proposer` 지침 숙지 후 직접 수행 — 에이전트 라벨 아님, `reviewer: unset`). Astra 정책상 독립 검토 아님.
> **대체 대상**: `output/260902/EX-info-20252F_classification.md`(Codex/OMX Sol 260902)는 25행 전부 줄번호 자리표시(L 뒤 물음표)·`GAP/PROVISIONAL` 스텁이라 배정이 0건이다. 이 문서가 그 실제 분류다 — 260902 파일은 수정하지 않는다(append-only).

> ✅ **261128 사용자 승인·반영 완료** — D1(IN-27~32 신설)·D2(기존 유형 갱신)·D3(IN-21 금지 완화: 이중 재귀 f(7)까지 허용)·D5(은행 태그 교체, `_build/type_map.tsv`) 반영. D4(교과서 정제)는 진행 중 — 코퍼스 ID는 기존 `SUP` 계열 재사용으로 결정. D6(IN-27 보강)은 미결. 반영 기록: `analysis/REV_LOG.md` `## output/261128`.

---

## §0 게이트 — 예상=관측, 중복0, BLOCKED 명시

| 항목 | 값 | 증거 |
|------|----|------|
| 예상(transcript 동결) | 25 | `transcript.md` 선택형 1~18(L42-L257) + 단답형1~7(L260-L342), 사실 기록 절 '결번 0, 중복 0' |
| meta.yml items | 25 | `corpus/EX-info-20252F/meta.yml:7` |
| 실측(본 분류) | 25 | 아래 §1 표 합계 (선택 18 + 단답 7) |
| 중복/결측/초과 | 0 | 생성 스크립트 assert(ID 25개 유일, §2 소속 합집합 = §1 25개) |
| BLOCKED(unreadable) | 0 | transcript 전 문항 판독 가능, verify_log `unreadable` 행 0 |
| 이미지 | 1 | `bindata/BIN0001.jpg` 표지 장식(문자 정보 없음, verify_log transcribe 행) — 문항 무관 |

> ⚠️ **정제물 사실 기록 불일치 1건(수정하지 않고 보고만 — type-proposer 규칙 3)**: transcript '사실 기록' 절은 단답형5의 `else`를 '안쪽 for와 같은 단계(8칸, for-else)'로 적었으나, 코드 본문(L306-L312)에서 안쪽 `for`는 4칸, `if`·`else`는 8칸이다 — 즉 **if-else**이고 for-else가 아니다. 실행 출력 44도 if-else 해석과 일치한다. 분류는 코드 본문을 따랐다(IN-27 보조 판정에 영향 없음). 사실 기록 절의 정정은 정제 담당(`type-extractor`) 몫이다.
> `pNN.png` 0장은 HWP 경로의 정상 상태다. 증거는 `transcript.md:줄번호`와 `verify_log.tsv`로 대체하며, `rendered_evidence_status`에 `no pNN (bindata 1)`로 표기한다.
> 정답 대조: 25개 코드/선지를 `python -I -X utf8`로 실행한 출력과 선지를 맞춰 함정(오답 선지가 어떤 오개념에서 나오는지)을 판정했다. 실행 출력: 1→7, 2→9, 4→`1 2 3`, 6→3, 8→63, 9→19, 10→5, 11→45, 12→emuos, 13→6, 14→`5 5`, 15→10, 16→4, 17→29, 18→52, 단1→7, 단2→240, 단3→31, 단4→13, 단5→44, 단6→15, 단7→4. 오답 선지의 유래를 계산으로 재현하지 못한 문항은 함정 칸을 `—`로 둔다(추측 기입 금지).

---

## §1 문항별 배정 — transcript 인용 → 판정 (25행, provenance-first)

> Tier는 `DIFFICULTY_RUBRIC` 요약표의 상대배점 `r = 배점 / 평균 4.0`(100점/25문항)으로 산정했다. ⚠️ 관측: 이 시험은 배점이 난이도 순이 아니다 — 예) 8번 분기 재귀가 3.2점(T1), 1번 단순 함수 호출이 4.1점(T3). 배점 Tier는 체감 난도와 다를 수 있다.

| 문항 | transcript 인용(핵심) | 증거 | 유형 판정 | 판정 근거(한 문장) | Tier | GAP/신규 | confidence |
|------|----------------------|------|-----------|-------------------|------|----------|------------|
| 선택 1 | `def add(a,b): return a+b` · `print(add(3,4))` | L42-L51 | **IN-19** | 두 매개변수 함수 정의·호출의 반환값 출력 — IN-19 패턴(정의+호출→반환값)과 일치 | T3 (4.1점) | — | high |
| 선택 2 | 리스트 for + `if i%2==1: break` 뒤 루프 밖 `print(i)` | L52-L63 | **GAP-IN-LOOPCTL** | break로 끝난 반복의 제어변수 값을 묻는다 — IN-06(누적)·IN-08(while 종료)과 요구 행동이 다르다 | T1 (3.4점) | 신규 제안: GAP-IN-LOOPCTL | high |
| 선택 3 | 다음 중 순차 탐색의 설명 | L64-L71 | **GAP-IN-CONCEPT** | 개념명 → 설명 선택(코드 없음). 기존 IN-17·18은 보안·CCL 한정이라 대상 외 | T3 (4.2점) | 신규 제안: GAP-IN-CONCEPT | high |
| 선택 4 | `for i in range(1,6): if i==4: break` 다음 줄 `print(i,end=' ')` | L72-L82 | **GAP-IN-LOOPCTL** (보조 IN-05) | break가 print보다 앞에 있어 4가 출력되지 않음을 판단 — 반복 제어 흐름 추적 | T3 (4.1점) | 신규 제안: GAP-IN-LOOPCTL | high |
| 선택 5 | 리스트의 길이를 반환하는 표현 — len/chr/ord/int/abs | L83-L86 | **IN-12** | 기능 서술 → 이름 선택. IN-12 사용 용어에 `len(리스트)` 등재 | T2 (3.7점) | — | high |
| 선택 6 | `for i in range(len(arr)): if arr[i]==target: print(i); break` | L87-L99 | **GAP-IN-SEARCHCODE** (보조 GAP-IN-LOOPCTL) | 순차 탐색 구현 코드가 찾은 위치(인덱스)를 출력 — 탐색 알고리즘 코드 추적 | T1 (3.3점) | 신규 제안: GAP-IN-SEARCHCODE | high |
| 선택 7 | 치환형 암호화 기법의 설명 | L100-L107 | **GAP-IN-CONCEPT** | 개념명 → 설명 선택 — Q03과 같은 골격 | T2 (3.8점) | 신규 제안: GAP-IN-CONCEPT | high |
| 선택 8 | `mystery(n)`: `n<=1` 종료 · 짝수 `n+mystery(n-2)` · 홀수 `n+mystery(n//2)` | L108-L122 | **IN-21** (보조 IN-04) | 재귀 호출 결과 추적. 단 **재귀 본문에 조건 분기(elif/else)로 다른 재귀 호출**을 두는 구조는 IN-21 260911 이력에서 '코퍼스 실물 없음'으로 기각된 축의 첫 실물 | T1 (3.2점) | — | high |
| 선택 9 | `while i<7: i+=1; if i%3==0: continue; total+=i` | L123-L137 | **GAP-IN-LOOPCTL** (보조 IN-08) | continue로 건너뛰는 회차를 빼고 누적 — 증가가 검사보다 앞이라 7이 포함됨 | T2 (3.7점) | 신규 제안: GAP-IN-LOOPCTL | high |
| 선택 10 | 전역 `x=7`, 함수 안 `x=3; return x+2` | L138-L150 | **IN-20** (보조 IN-19) | 같은 이름 지역·전역 변수 — 함수 안 지역 x 사용 판단 | T4 (4.4점) | — | high |
| 선택 11 | `d={17:16, 14:15}; print(d[14]+30)` | L151-L159 | **GAP-IN-DICT** | 정수 키 딕셔너리 조회 후 연산 — 리스트 인덱싱(IN-09)이 아니라 키 조회 | T2 (3.6점) | 신규 제안: GAP-IN-DICT | high |
| 선택 12 | `for k in key: result += text[k-1]` · plain `mouse` · key `[5,1,3,2,4]` | L160-L175 | **GAP-IN-CRYPTCODE** (보조 IN-19) | 전치 암호 함수의 암호문 추적(키의 k → text[k-1]) | T3 (4.0점) | 신규 제안: GAP-IN-CRYPTCODE | high |
| 선택 13 | `f(n)`: `n==1 → 1`, `n + f(n-1)`, `f(3)` | L176-L187 | **IN-21** | 합 누적 재귀 | T4 (4.3점) | — | high |
| 선택 14 | `global x; x=x+2; return x` · `print(x,b)` | L188-L201 | **IN-20** | global 선언으로 전역값이 바뀌었는지 판단 | T3 (4.1점) | — | high |
| 선택 15 | `sum(d.values())` | L202-L210 | **GAP-IN-DICT** (보조 IN-13) | values() 메서드 결과에 내장 함수 적용 | T1 (3.4점) | 신규 제안: GAP-IN-DICT | high |
| 선택 16 | 버블 정렬 이중 for + `if arr[j]>arr[j+1]: 교환; count+=1` | L211-L225 | **GAP-IN-SORTCODE** (보조 IN-07) | 정렬 구현 코드의 교환 횟수 카운터 추적 | T3 (4.2점) | 신규 제안: GAP-IN-SORTCODE | high |
| 선택 17 | `global v; v=v+2; n=n+v; return n` · `print(calc(5)+v)` | L226-L239 | **IN-20** (보조 IN-19) | global 갱신과 매개변수 연산이 함께 있는 식 — 호출 뒤 v 값 반영 | T3 (4.2점) | — | high |
| 선택 18 | `for i in range(1,11): if i%3==0: continue / elif i%5==0: s+=i*2 / else: s+=i` | L240-L257 | **GAP-IN-LOOPCTL** (보조 IN-06) | continue와 elif 가중 누적이 한 반복 안에 결합 | T4 (4.3점) | 신규 제안: GAP-IN-LOOPCTL | high |
| 단답 1 | `fruit['바나나']=7` 뒤 조회 | L260-L267 | **GAP-IN-DICT** | 기존 키 값 수정 후 조회 | T3 (4.0점) | 신규 제안: GAP-IN-DICT | high |
| 단답 2 | `recur(n)`: `n==0 → 2`, `(n+1)*recur(n-1)`, `recur(4)` | L268-L277 | **IN-21** | 곱 누적 재귀, 종료값이 1이 아닌 2 | T3 (4.0점) | — | high |
| 단답 3 | `a.update(b)` · `c=a.pop(3)` · `sum(a.values())+c` | L278-L291 | **GAP-IN-DICT** | update·pop·values 연쇄 뒤 상태와 반환값을 함께 추적 | T3 (4.0점) | 신규 제안: GAP-IN-DICT | high |
| 단답 4 | `f(n)= f(n-1)+f(n-2)` · `f(7)` | L292-L301 | **IN-21** | 이중 재귀 호출(피보나치). IN-21 금지·주의 '손으로 추적 가능한 깊이(≤5)'·'fibo는 학습지 예시로만'과 **기출이 충돌** | T3 (4.0점) | — | high |
| 단답 5 | 이중 for + 안쪽 `if i+j==3: break / else: sum_val += i*10+j` | L302-L314 | **GAP-IN-LOOPCTL** (보조 IN-07) | 안쪽 break가 안쪽 반복만 끝냄을 추적 | T3 (4.0점) | 신규 제안: GAP-IN-LOOPCTL | high |
| 단답 6 | `def s(n): s=0; for ...: s=s+i; return s` | L315-L325 | **IN-19** (보조 IN-06) | 함수 안 반복 누적 반환. 함수 이름과 지역 변수 이름이 같음(s) | T4 (5.0점) | — | high |
| 단답 7 | 선택 정렬 + `if min_idx != i: 교환; count+=1` | L326-L342 | **GAP-IN-SORTCODE** (보조 IN-07) | 정렬 코드 카운터 — 위치가 실제로 바뀔 때만 셈 | T4 (5.0점) | 신규 제안: GAP-IN-SORTCODE | high |

**집계**: 기존 유형 직접 배정 10건(IN-19 2 · IN-20 3 · IN-21 4 · IN-12 1) + GAP 15건(신규 제안 6그룹).

---

## §2 통합 — 관찰된 변형축·함정 (재사용 증거)

| group_id | member_item_ids | type_disposition | variation_axis_1 | variation_axis_2 | observed_trap | importance_source_axis | common_types_disposition | catalog_disposition | generator_id | row_kind |
|---|---|---|---|---|---|---|---|---|---|---|
| GAP-IN-LOOPCTL | 선택 2,선택 4,선택 9,선택 18,단답 5 | reusable | 제어문 종류: break(Q02·Q04·S5) vs continue(Q09·Q18) | 반복 구조: 리스트 for(Q02) · range for(Q04·Q18) · while(Q09) · 이중 for 안쪽 break(S5) | break 직전 원소·값을 답함(Q02 ④ · Q04 ④) | ★(기출 1회차 5문항) | C-00 해당 없음 | 신규 제안 (IN-27 가안) | GAP-IN-LOOPCTL | reusable |
| GAP-IN-DICT | 선택 11,선택 15,단답 1,단답 3 | reusable | 조작: 조회(Q11) · 값 수정(S1) · values+sum(Q15) · update/pop 연쇄(S3) | 키 자료형: 정수 키(Q11) · 문자열 키(Q15·S1) · 정수·문자열 혼합(S3) | 키와 값 혼동(Q11 ① · Q15 ①) | ★(기출 1회차 4문항) | C-00 해당 없음 | 신규 제안 (IN-28 가안) | GAP-IN-DICT | reusable |
| GAP-IN-CONCEPT | 선택 3,선택 7 | reusable | 대상 개념: 순차 탐색(Q03) · 치환형 암호(Q07) | 오답 출처: 같은 단원 인접 개념(이진 탐색, Q03) · 다른 단원 개념(압축, Q07) | 인접 개념의 특성을 오답에 섞음 | ★(기출 1회차 2문항) | C-00 해당 없음 | 신규 제안 (IN-29 가안) | GAP-IN-CONCEPT | reusable |
| GAP-IN-SORTCODE | 선택 16,단답 7 | reusable | 정렬 종류: 버블(Q16) · 선택(S7) | 카운터 조건: 교환할 때마다(Q16) · 위치가 바뀔 때만(`min_idx != i`, S7) | — | ★(기출 1회차 2문항) | C-00 해당 없음 | 신규 제안 (IN-30 가안) | GAP-IN-SORTCODE | reusable |
| GAP-IN-SEARCHCODE | 선택 6 | singleton | — | — | 인덱스 vs 1부터 센 위치 | ★(기출 1회차 1문항) | C-00 해당 없음 | 신규 제안 (IN-31 가안) | GAP-IN-SEARCHCODE | singleton |
| GAP-IN-CRYPTCODE | 선택 12 | singleton | — | — | — | ★(기출 1회차 1문항) | C-00 해당 없음 | 신규 제안 (IN-32 가안) | GAP-IN-CRYPTCODE | singleton |
| IN-19 | 선택 1,단답 6 | reusable | 매개변수 수: 2개(Q01) · 1개(S6) | 본문: 단일 return(Q01) · 반복 누적 후 return(S6) | 인자 하나를 반환값으로 읽음(Q01) | ★(기출 1회차 2문항) | — | 유지 · 상태 승격 제안 검증(부교재)→검증 | IN-19 | reusable |
| IN-20 | 선택 10,선택 14,선택 17 | reusable | global 유무: 없음(Q10) · 있음(Q14·Q17) | 출력 대상: 반환값(Q10) · 전역값+반환값(Q14) · 반환값+호출 뒤 전역값(Q17) | 전역 갱신을 무시(Q14 ② · Q17 ③) | ★(기출 1회차 3문항) | — | 유지 · 상태 승격 제안 검증(부교재)→검증 | IN-20 | reusable |
| IN-21 | 선택 8,선택 13,단답 2,단답 4 | reusable | 누적: 합(Q08·Q13) · 곱(S2) · 두 호출 합(S4) | 재귀 구조: 단일 호출(Q13·S2) · 분기별 다른 호출(Q08) · 이중 호출(S4) | 종료값 누락(Q13 ②) | ★(기출 1회차 4문항) | — | 유지 · 상태 승격 제안 + 축·금지 개정 결정요청 | IN-21 | reusable |
| IN-12 | 선택 5 | singleton | — | — | 타 단원 함수 오답 배치 | ★(기출 1회차 1문항 — 2025-2M과 합쳐 2회차) | — | 유지(근거 누적) | IN-12 | singleton |

---

## §3 카탈로그 disposition — 신규 유형 필요 여부

- 25문항 중 **카탈로그 직접 배정 10건** + **GAP 15건**. 2025-2M(중간) 기반 카탈로그는 반복문 기본·리스트·문자열을 덮지만, 기말의 **반복 제어(break·continue)·딕셔너리·탐색·정렬·암호** 영역은 덮지 않는다 — 기말 범위가 중간과 다른 단원으로 이동했다는 관측과 일치한다.
- GAP 6그룹은 기존 접두어 `IN`의 **번호 연장(IN-27~)** 으로 제안한다 — 새 접두어가 아니므로 CODE_REGISTRY §5-4(파일 내 연속 번호)에 해당한다. 단 번호 부여는 비가역이므로(§5-7) **가안 번호**이며, 사용자 승인 뒤 CODE_REGISTRY §1 `IN` 행의 번호 현황(1~26 → 1~32)을 먼저 고치고 부여한다. 신규 유형 초안 전문은 `261128_02_info_bank_type_proposal.md` §2.
- **기존 유형 갱신 제안**(정본 직접 수정 아님 — 결정 요청):
  1. IN-19·IN-20·IN-21: 상태 `검증(부교재)` → `검증`(기출 확인). 중요도는 축 병기로 재산정 — 예) IN-21 `★(기출 1회차 4문항) · ★★★(학습지 4문항)`.
  2. IN-21 변형 축: 「재귀 본문 조건 분기(분기마다 다른 재귀 호출)」 — 260911 이력에서 '코퍼스 실물 없음'으로 **기각된 축의 첫 실물이 기말 8번**이다. 등재 여부는 결정 요청.
  3. IN-21 금지·주의: '`fibo`처럼 호출이 급증하는 코드는 학습지에 예시로만 있고 답란이 없다 · 깊이 ≤5'와 **기말 단답4 `f(7)` 피보나치가 충돌**한다. 금지의 개정 여부는 결정 요청(원칙 12-a — 제안자가 자를 고치지 않는다).
  4. IN-12: 출제 빈도에 2025-2F 선택 5 추가(2회차). 내장 함수 `len`을 묻고, 암호 단원 함수(`chr`·`ord`)를 오답으로 둔 관측 추가.
  5. info.md `scope: partial` 표: `EX-info-20252F` N=25 / M=25 / 전건 분류로 갱신.
  6. `analysis/curriculum_2022.md` 정보 절의 '기말 미분류 — 중간/기말 경계 미확정' 문장: 이 분류로 **2025 기말이 함수·재귀·딕셔너리·탐색·정렬·암호·반복 제어를 다뤘다**는 관측이 생긴다. 범위 경계 확정은 공지 우선이므로(원칙 7) 관측으로만 기록할 것을 제안.

---

## §4 COMMON_TYPES disposition

- `analysis/catalog/COMMON_TYPES.md` 대조: 정보 과목은 공통유형 등재 대상 관측이 없다 — 해당 없음(C-00). GAP-IN-CONCEPT(개념명 → 설명 선택)는 타 과목 '개념 정의 식별'과 형식이 같으나, 승격은 2과목↑/2회차↑ 반복 시에만 하므로 제안하지 않는다.

---

## §5 Provenance — 다른 AI가 근원을 찾는 경로

```
1) ID로 원천 찾기: EXTRACTION_LOG.md #62 → origin_data/2025_2학기_1학년_기말/2025_2학기_기말_1학년_정보_고사원안.hwp
2) 정제 찾기: corpus/EX-info-20252F/meta.yml (items:25, transcribed_at:2026-08-26, render_tool:hwp2md.py)
         + corpus/EX-info-20252F/transcript.md shafe07ad3 L42-L342 (원문 유지)
         + corpus/EX-info-20252F/verify_log.tsv (transcribe 6행, unreadable 0)
         + corpus/_images/EX-info-20252F/bindata/BIN0001.jpg (표지 장식)
3) 분류 찾기: output/261128/261128_01_EX-info-20252F_classification.md (본 파일) + _items.tsv · _types.tsv (11열, BOM)
4) 유형 찾기: analysis/catalog/info.md IN-01~26 + GAP 6그룹은 261128_02 §2 신규 초안(IN-27~32 가안)
5) 검증: transcript 25 == meta 25 == 분류 25 == _items.tsv 25행
```

---

## §6 다음 조치 (draft — 승인 전 append 금지)

- **HARVEST_LOG draft**:
  ```
  261128	EX-info-20252F	IN-27~IN-32(가안)	IN-12·IN-19·IN-20·IN-21	-	0	1차 분류: 25문항 transcript 독립 배정(기존 10 + GAP 15→신규 6), output/261128/261128_01_EX-info-20252F_classification.md
  ```
- **EXTRACTION_LOG #62 갱신안**: 상태 `추출완료` → `분석완료`, 비고에 '261128 1차 분류 25/25(output/261128/261128_01_…)' 추가.
- **CODE_REGISTRY**: §1 `IN` 번호 현황 1~26 → 1~32(승인 시). 새 접두어 없음.

> 본 파일은 **제안 문서**이며 정본을 직접 수정하지 않는다.

---

## §7 검증 체크리스트 (작성자 self-check — 독립 검증 아님)

- [x] transcript 25 == meta items 25 == §1 25행 == `_items.tsv` 25행
- [x] 모든 행에 `L` 줄번호 증거, 자리표시 0건
- [x] BLOCKED 0 (verify_log unreadable 0)
- [x] reusable 8그룹 모두 변형축 2개 기재, singleton 2그룹은 `—`
- [x] TSV 2종 BOM UTF-8, 11열
- [x] 미등록 번호(IN-27~)는 §3에서 가안·신설 제안으로 분리
- [x] `python tools/check_classification.py --check output/261128/261128_01_EX-info-20252F_classification.md` → `warnings=0 failures=0` · `experiment-gate: PASS` · exit 0 (스텁 검사기 — advisory)
