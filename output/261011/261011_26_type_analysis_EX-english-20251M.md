---
class: proposal
author: 메인 루프 (Claude Code = claude-opus-5-5, opus-only) — type-proposer 지침
independence: author-selfcheck
unit: EX-english-20251M (2025-1M 공통영어1 — 선택 23(70) + 서답 5(30))
scope: full — 28/28
intake: analysis/refine/261011_EX-english-20251M_intake_audit.md PASS
gate: output/261011/261011_english_20251M_gate.json (pass)
data: output/261011/261011_english_20251M_assignments.json
answer_key: 2025-1M 정답 PDF p1 공통영어 열(배점 합 70.0) · p2 서3. 서1·2·4·5는 키 미공개(작성자 모범답)
---

# 공통영어1 2025 1학기 중간 — 문항별 유형 분석

## 0. 대조

N 28 = M 28, 배점 100. 신규 후보 0.

| 유형 | 문항 | 수 |
|---|---|:-:|
| T-01 제목·주제 | 5·6·13 | 3 |
| T-02 일치·불일치·추론 | 1·4·9 | 3 |
| T-03 밑줄 함축·사례 | 2·3·10·22 | 4 |
| T-04 어법 | 23 | 1 |
| T-05 어휘 | 8·16·17 | 3 |
| T-06 빈칸 | 12·14·15 | 3 |
| T-07 순서 | 18 | 1 |
| T-08 삽입 | 19·20·21 | 3 |
| T-10 요약 | 7 | 1 |
| T-12 복수 지문 | 11 | 1 |
| W-02 어휘 빈칸 | 서답3 | 1 |
| W-03 제시어 재구성·의미·이유 답 | 서답1·2·4·5 | 4 |

## 1. 배정 근거·경계

- **1 → T-02**: 지문 4단락을 「About the Experiment」 정리표(목적·참가자·3단계 절차)로 바꿔 불일치를 고른다. **표 정리형 일치** 변형이다.
- **3 → T-03**: 한 지문의 밑줄 ⓐ~ⓔ 다섯 곳의 의미를 한 문항에서 판정한다(정답 ⓔ는 「누가 관대하다고 느끼나」의 주체 교체). 한 문항 다중 밑줄은 T-03의 새 형식 관측이다.
- **10 → T-03**: 밑줄 명제(「삶을 숫자로 바꾸는 것은 도덕적으로 차단한다」)에 맞는 「사례와 근거」를 고른다. 오답 ②④⑤는 통계의 착시(비율·평균) 사례라 명제와 다른 축이다. **개념 → 새 사례 적합 판정** 하위형의 현행 첫 관측이다(2025-2M 선택1·10보다 앞).
- **11·12**: [11-12] 공유 지문. 11은 (A)·(B) 종합 불일치라 T-12이고, 12는 (B)의 빈칸이라 T-06이다.
- **서답1·2 → W-03**: 제시어 재구성 + 단어 수 조건은 있지만 **문법 필수 지시가 없다**. 카탈로그 W-01 전제에 따라 W-01이 아니다(2024-2F 서답3 선례).
- **서답4·5 → W-03**: 밑줄 의미·이유를 영어 완전한 문장으로 답한다(대문자·마침표 규칙).

## 2. 추세 (2024-1M 대비 — 2015 → 2022 세대 전환)

- 선택형 26 → 23, 서답형 6 → 5. **문장 삽입(T-08)이 1 → 3**으로 늘고 무관 문장(T-09)은 2 → 0이 되었다.
- 공유 지문이 [1-2]·[3-서1]·[8-9]·[11-12] 4개로, 2024-1M(2개)보다 많다. 한 지문에 선택형과 서답형을 함께 거는 설계가 이어진다.
- 서답형에서 문법 필수 조건 영작(W-01)이 2(2024-1M) → 0이 되었다. 제시어 재구성·의미 서술(W-03) 중심이다.
- 고배점(3.4 이상): 4 추론 일치(3.5)·11 복수 지문(3.5)·12(3.4)·18 순서(3.4)·21 삽입(3.6).

## 3. 열린 문제

- 서답 1·2·4·5 공식 키 미공개 — 모범답은 채점 허용 범위를 확정하지 않는다.

## 4. 문항별 해부

| 문항·배점 | 근거 | 주어진 것 | 요구 행동 | 풀이 골격 | 함정 | 유형 | 정답 |
|---|---|---|---|---|---|---|---|
| 선택1 (3) | transcript L42–55; p02 | [1-2] 미네소타 기아 실험 4단락 + 「About the Experiment」 정리표 ①~⑤ | 표 정리 내용 불일치 | 참가자는 브로셔에 응한 자원자 → 「강제 참여」 ② | 단계별 칼로리·증상 세부(④) 의심 | T-02 | ② |
| 선택2 (2.2) | transcript L56–61; p02 | [1-2] 밑줄 「the answer was far more complex than simply, "Give them food."」 | 밑줄 함축 | 재활기 우울·혼란 지속 → 심리적 지원도 필요 ⑤ | 식량 생산 수단(④) 연상 | T-03 | ⑤ |
| 선택3 (3.3) | transcript L62–72; p03 | [3-서1] (A) 고교 점심 지형 + 밑줄 ⓐ~ⓔ | 밑줄 다섯 곳의 의미 중 부적절 | ⓔ는 「외모·태도가 다른 학생이 연극반을 더 관대하다고 느낌」 — 주체를 연극반으로 뒤바꾼 ⑤ | 밑줄 여러 곳을 한 문항에서 판정 — 시점(누가 느끼나) 교체 | T-03 | ⑤ |
| 서답1 (5) | transcript L73–82; p03 | (A)+(B) 종합 + <조건> 제시어(비교급 구 재료)·(나)는 (A)에서 찾아 추가 | 제시어 재구성 영작 + 찾아 쓰기 | The groups who have the center table outdoors have far more positive views toward a school than those who see themselves as losers. (작성자 모범답) | 비교 대상(than 이하) 순서 뒤집음 | W-03 | The groups who have the center table outdoors have far more positive views toward a school than those who see themselves as losers. |
| 선택4 (3.5) | transcript L83–91; p04 | Chaparral 고교 — 교외 학교 폭력·중퇴율·학교 중심성 | 추론 일치 | 부적응 학생이 더 이상 떠나지 않음 → 다양한 요구에 대응해야 ③ | 다양성(①)·도심 폭력 통념(②) 반대 | T-02 | ③ |
| 선택5 (2.6) | transcript L92–98; p04 | 문제 학생과 소외 경험 | 주제 | 경제보다 가족·이전 사회 경험 → 주변화 경험이 학교 위기에 반영 ⑤ | 경제 요인(④) 반대 | T-01 | ⑤ |
| 선택6 (2.5) | transcript L99–105; p04 | 팩트체커의 업무 | 제목 | 정확성 유지 → ③ | 경험 부족(②) 세부 | T-01 | ③ |
| 선택7 (2.4) | transcript L106–118; p05 | Vorick 가족 — 오보 피해 | 요약 (A)(B) | harassment / prior to → ① | after(②) 시점 반전 | T-10 | ① |
| 선택8 (2.5) | transcript L119–123; p05 | [8-9] 신문·잡지의 팩트체킹 + 밑줄 ⓐ~ⓔ | 밑줄 낱말 부적절 | 뉴요커는 팩트체킹 우수로 유명 → dubious(의심스러운) ③ | ② rigid 시간 제약 | T-05 | ③ |
| 선택9 (3) | transcript L124–129; p05 | [8-9] 같은 지문 | 불일치 | 70~80년대 기준 하락 후 브라운이 재건 → 「안정적으로 유지」 ② | 루머 사례(③) 참 판단 | T-02 | ② |
| 서답2 (5) | transcript L130–144; p06 | (A) 초기 팩트체킹 + (B) 가상 인터뷰 빈칸 (가)(나) | 제시어 전부 + 단어 수(6·7) 조건 영작 | (가) the long-term effects of false information (나) the editors should have double-checked their facts (작성자 모범답) | (나)를 6단어(should double-check)로 써서 단어 수 위반 | W-03 | (가) the long-term effects of false information (나) the editors should have double-checked their facts |
| 선택10 (3.3) | transcript L145–165; p06 | 숫자로 바꾼 삶 — 밑줄 「turning people's lives into numbers is morally insulating」 | 밑줄 의미에 해당하는 사례와 근거 | 수치가 개인의 고통을 담지 못함 → 지진 사망자 2,000명 ③ | 통계 왜곡(②④⑤) 사례 — 「도덕적 차단」이 아닌 「수치 착시」 | T-03 | ③ |
| 선택11 (3.5) | transcript L166–180; p07 | [11-12] (A) 피아제 — 도덕성 자기 구성 + (B) 피아제 — 조작·또래 토론 | 두 지문 불일치 | (B)는 또래와 함께 관찰·행동으로도 지식 획득 → 「남을 보지 말고 혼자」 ② | 양쪽 공통 진술(④⑤) 참 판단 | T-12 | ② |
| 선택12 (3.4) | transcript L181–187; p07 | [11-12] (B)의 빈칸 | 빈칸(또래 토론의 역할) | 인지 갈등 유발 → 인지 발달 기회 제공 ① | 성인 직접 학습(②) 반대 | T-06 | ① |
| 선택13 (2.9) | transcript L188–194; p08 | 주인공과 관객의 관계 | 제목 | 관객이 동일시할 수 있게 → ④ | 적·친구 경계 지우기(⑤) 반대 | T-01 | ④ |
| 선택14 (2.7) | transcript L195–201; p08 | 과학의 다양성과 객관성 | 빈칸(조건절) | 다양한 집단이 연구할 때 신뢰 → ③ | 통일된 집단(②) 반대 | T-06 | ③ |
| 선택15 (3.1) | transcript L202–209; p08 | 자율주행 비유와 의료 기술 | 빈칸(현재 단계) | 개인 맞춤 진료 가능 → 환자를 개별자로 이해 ① | 자율주행 문장(②)을 그대로 | T-06 | ① |
| 선택16 (3.2) | transcript L210–211; p09 | 과학의 문화적 성격 | 밑줄 낱말 부적절 | 순수 객관 세계는 「발견」되는 것 → created ⑤ | ④ uninfluenced | T-05 | ⑤ |
| 선택17 (3.2) | transcript L212–213; p09 | 소비와 투자 | 밑줄 낱말 부적절 | 교육 투자 우선 → 경제 성장 「증진」 → reduced ⑤ | ② richer | T-05 | ⑤ |
| 선택18 (3.4) | transcript L214–225; p09 | 청년 이주의 영향 | 순서 배열 | B(가계 차원) → A(This means 부모 부양) → C(In addition 공동체 차원) → ② | (C) In addition 위치 | T-07 | ② |
| 선택19 (3.1) | transcript L226–230; p09 | 플라톤의 사랑과 아름다움의 형상 + 삽입문(삼각형) | 문장 삽입 | 삼각형의 추상 관념 뒤 → ⑤ | ④ 숫자 5 예시 뒤 | T-08 | ⑤ |
| 선택20 (3.3) | transcript L231–236; p10 | 알고리즘과 꿀벌 춤 + 삽입문 「Instead, they evaluate …」 | 문장 삽입 | just tell other bees가 아님(However) → Instead → ④ | ③ 위치 | T-08 | ④ |
| 선택21 (3.6) | transcript L237–243; p10 | 감정의 분자적 이해 + 삽입문 「But it does remind us …」 | 문장 삽입 | 영향은 줄지 않음 → But 통제 능력 상기 → ③ | ② 위치 | T-08 | ③ |
| 선택22 (3.2) | transcript L244–250; p10 | 공감의 스포트라이트 — 밑줄 「empathy really is a spotlight」 | 밑줄 함축 | 특정 사례에 집중 → 다수의 고통에 눈멂 ③ | 공정한 대우(①) 반대 | T-03 | ③ |
| 선택23 (3.1) | transcript L251–252; p10 | 자기 돌봄 | 어법 오류 | 관계사 the one of whom can change → who ⑤ | ② make yourself helpful(목적격 보어 형용사) | T-04 | ⑤ |
| 서답3 (10) | transcript L253–262; p11 | <보기> 어휘 12개 + 5문장 빈칸 | 어휘 선택 빈칸 | speak up / divisive / stick to / consequence / anxious (공식 키) | 형용사·명사 품사 혼동 | W-02 | speak up / divisive / stick to / consequence / anxious |
| 서답4 (5) | transcript L263–271; p11 | 밑줄 「A little black hole inside of me swallowed my voice」 | 의미를 영어 완전한 문장으로 | I could not speak up because I was afraid of being ridiculed or being wrong. (작성자 모범답) | 비유를 그대로 옮김 | W-03 | I could not speak up because I was afraid of being ridiculed or being wrong. |
| 서답5 (5) | transcript L272–281; p11 | Hawaiian 피자 유래 | 이유를 영어 완전한 문장으로 | It is called "the Hawaiian" because that was what was written on the pineapple can. (작성자 모범답) | 하와이 재료 때문이라고 오답 | W-03 | It is called "the Hawaiian" because that was what was written on the pineapple can. |
