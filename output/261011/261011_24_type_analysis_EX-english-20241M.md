---
class: proposal
author: 메인 루프 (Claude Code = claude-opus-5-5, opus-only) — type-proposer 지침
independence: author-selfcheck
unit: EX-english-20241M (2024-1M 영어, 2015 개정 — 선택 26(70) + 서답 6(30))
scope: full — 32/32
intake: analysis/refine/261011_EX-english-20241M_intake_audit.md PASS
gate: output/261011/261011_english_20241M_gate.json (pass)
data: output/261011/261011_english_20241M_assignments.json
answer_key: 2024-1M 선택형 정답 PDF 영어 열(25·26번은 열이 한 칸 당겨짐 — 배점 합 70.0으로 확인) · 서답형 정답 PDF 서1·서4. 서2·3·5·6은 키 미공개(작성자 모범답)
---

# 영어 2024 1학기 중간 — 문항별 유형 분석

## 0. 대조

N 32 = M 32, 배점 100. 신규 후보 0 — 전 문항 기존 T/W 유형.

| 유형 | 문항 | 수 |
|---|---|:-:|
| T-01 제목 | 2·9·10 | 3 |
| T-02 일치·불일치 | 3·4·6 | 3 |
| T-03 밑줄 함축 | 11·12 | 2 |
| T-04 어법 | 13·14 | 2 |
| T-05 어휘 | 15·16·17 | 3 |
| T-06 빈칸 | 18·19·20 | 3 |
| T-07 순서 | 5·23·24 | 3 |
| T-08 삽입 | 1 | 1 |
| T-09 무관 | 21·22 | 2 |
| T-10 요약 | 25·26 | 2 |
| T-12 [A][B] 복수 지문 | 7·8 | 2 |
| W-01 문법 필수 조건 영작 | 서답2·3 | 2 |
| W-02 어휘 빈칸(어형 변화) | 서답4 | 1 |
| W-03 내용 정리·찾아 쓰기·질문 답 | 서답1·5·6 | 3 |

## 1. 배정 근거·경계

- **서답2 → W-01**: (B)에 「의문사절을 활용할 것」이라는 문법 지시가 명시돼 있다. 카탈로그 W-01 전제(문법 필수 지시)를 충족한다. (A)는 한 단어 찾아 쓰기라 W-03 성분이 섞여 있다.
- **서답3 → W-01**: 제시어 전부 사용 + **It~that 강조구문** + 16단어 이내. 조언 내용을 [A]·[B]에서 추론해 조건 영작으로 출력한다.
- **서답5·6 → W-03**: 동아리 광고를 읽고 영어 질문에 완전한 문장으로 답한다. 대화 기반 조언(W-04)이 아니라 지문 정보 답변이다. **서답형에 「광고문 + 영어 질문 답」 형식**이 2문항 들어간 회차다.
- **7·8 → T-12**: [A] 의료 제도 설명 + [B] 대화·국가 사례. 8은 밑줄 「This system」의 사례 귀속(독일만 해당, 콩고는 반례)을 [B]로 판정한다. T-12의 「이론 → 사례 적용」 축의 2015 세대 관측이다(2024-2F 15, 2025-2F 4·6과 같은 축).
- **공유 지문**: [2-3](2·3), [4, 서답2](4·서답2)처럼 한 지문에 선택형과 서답형을 함께 거는 설계가 이미 2024-1M부터 있다.

## 2. 추세 (2015 세대 — 현행 2025-1M 대비는 P4 갱신안에서)

- 선택형 26문항이 T-01~T-10·T-12에 고르게 분포하고, 순서 배열(T-07)이 3문항으로 가장 많은 축 중 하나다.
- 고배점(3.1 이상): 6 원격 교육 불일치(3.2)·7·8 복수 지문(3.2·3.4)·16 어휘(3.1)·20 빈칸(3.1)·26 요약(3.2). **복수 지문과 긴 환언형 선지**가 고배점 축이다.
- 서답형 30점 = 찾아 쓰기 1 + 조건 영작 2 + 어형 빈칸 1 + 광고 질문 답 2.

## 3. 열린 문제

- 서답 2·3·5·6 공식 키 미공개 — 위 모범답은 채점 허용 범위를 확정하지 않는다.

## 4. 문항별 해부

| 문항·배점 | 근거 | 주어진 것 | 요구 행동 | 풀이 골격 | 함정 | 유형 | 정답 |
|---|---|---|---|---|---|---|---|
| 선택1 (2.5) | transcript L59–63; p02 | 경영·공학 전공 비교 글 + 삽입문 「But these disciplines also provide … graduate school」 | 문장 삽입 | 취업 → But 대학원 기반 → MBA 예시 앞 ① | 대학원 예시(②③) 뒤에 넣음 | T-08 | ① |
| 서답1 (5) | transcript L64–72; p02 | 전공 선택 도입 글 + <답안> 요약 빈칸 (A)(B) | 본문 단어 변형 없이 찾아 쓰기 | (A) popularity (B) practical (공식 키) | (B)에 concrete(부분 점수 1점) | W-03 | (A) popularity (B) practical |
| 선택2 (2.5) | transcript L73–80; p02 | [2-3] 전공별 성비·STEM 여성 과소대표 원인 | 제목 | 성별 전공 선호 격차와 이유 → ② | 공통점(③)·노력(④) 과장 | T-01 | ② |
| 선택3 (2.9) | transcript L81–86; p02 | [2-3] 같은 지문 | 일치 | 공학 남성 최다·생물 여성 최다 → ④ | 경영 여성 비율을 다른 전공과 비슷하다고(①), 14%를 10% 미만으로(③) | T-02 | ④ |
| 선택4 (2.9) | transcript L87–94; p03 | [4, 서2] 동종요법 옹호 글 | 불일치 | 필자는 오래 살아남은 관행을 근거로 반박 → 「살아남지 못했다」 ⑤ | 수치(400명)·시제 세부 | T-02 | ⑤ |
| 서답2 (4) | transcript L95–102; p03 | 같은 지문 밑줄 「Belief is just as powerful」 + <답안> 빈칸 | (A) 한 단어 (B) 의문사절 활용(문법 필수) 영작 | (A) homeopathy (B) how it works (작성자 모범답 — 키 미공개) | (B)를 명사구로 써서 의문사절 조건 위반 | W-01 | (A) homeopathy (B) how it works |
| 선택5 (2.5) | transcript L103–109; p03 | 민간 의료 국가의 보험 | 순서 배열 | C(그러나 모두 감당 못함·지원) → A(그런 안전망 없는 나라) → B(단점·장점) → ④ | (A)의 such safety net 지시 대상 | T-07 | ④ |
| 선택6 (3.2) | transcript L110–116; p04 | 원격·대면 교육 비교 | 불일치(환언 긴 선지) | 기술이 대면 수업의 주된 소통 수단이라는 ③은 본문(에세이 작성용 컴퓨터) 반대 | 200년·20년 수치 환언(①②) 의심 | T-02 | ③ |
| 서답3 (6) | transcript L117–130; p04 | [A] 교사 역할 글 + [B] 학생·저자 대화 빈칸 | 제시어 전부 + It~that 강조구문 + 16단어 이내 조언 영작 | It is the student with the choice that should weigh the benefits and drawbacks of each approach. (작성자 모범답) | 강조 대상과 that절 동사 수일치·단어 수 초과 | W-01 | It is the student with the choice that should weigh the benefits and drawbacks of each approach. |
| 선택7 (3.2) | transcript L131–144; p05 | [A] 무상 공공의료 모델 + [B] 찬반 대화 | 불일치 | 비용 증가로 재정 부담 「또는 질 하락」 → 질 유지 ④가 불일치 | [B] 인물 입장 추론(⑤) 참 판단 | T-12 | ④ |
| 선택8 (3.4) | transcript L145–158; p05 | [A] 공공·민간 혼합(This system) + [B] 독일·콩고 사례 | 밑줄 대상 설명 중 틀린 것 | 콩고는 의사 접근 불가 사례 → 둘 다 예시라는 ⑤ 거짓 | 독일만 예시임을 놓침 | T-12 | ⑤ |
| 선택9 (2.5) | transcript L159–165; p06 | 가로수 생존과 지하 요인 | 제목 | 토양·물·하수관 = 지표 아래 요소 → ④ | 물만(③)·숲 나무(⑤) 소재 연상 | T-01 | ④ |
| 선택10 (2.7) | transcript L166–172; p06 | 의식·잠재의식과 감정 | 제목 | 반응 기억은 잠재의식이 보관 → ⑤ | 긍정적 사고(③) 일반론 | T-01 | ⑤ |
| 선택11 (2.7) | transcript L173–180; p06 | 가십 심리 — 밑줄 「as unrevealed information it remains socially inactive」 | 밑줄 함축 | 드러내지 않으면 사회적 가치 없음 → ① | 공유해도 영향 없음(③) 반대 진술 | T-03 | ① |
| 선택12 (2.6) | transcript L181–187; p07 | 가상 세계와 신화 — 밑줄 「that threshold is reached」 | 밑줄 함축 | 믿는 사람이 사회 규모로 충분히 늘면 → ③ | 역사적 증거(①) 연상 | T-03 | ③ |
| 선택13 (2.4) | transcript L188–189; p07 | 2019 타깃 광고 설문 서술 | 어법 오류 | 주어 the gap … were → was ④ | ③ that(=the percentage) 대명사 | T-04 | ④ |
| 선택14 (2.4) | transcript L190–191; p07 | 북미 음식 문화 상실 | 어법 오류 | 동격 evidence which → that ⑤ | ① not only 도치 have, ③ 관계사 what | T-04 | ⑤ |
| 선택15 (2.5) | transcript L192–201; p07 | 선택적 노출 개념 | (A)(B)(C) 어휘 짝 | Selective / few / easily → ② | 과거 뉴스원 수(B) 대비 오판 | T-05 | ② |
| 선택16 (3.1) | transcript L202–203; p08 | 원격 교육 역사·현재 | 밑줄 낱말 부적절 | 사회 변화가 계속 교육 수요를 「촉진」 — suspended(중단)는 반대 → ④ | ② inadequate(정치 불안이 만든 부족한 기회) 반전 의심 | T-05 | ④ |
| 선택17 (2.5) | transcript L204–205; p08 | 닷컴 광고 교환 회계 | 밑줄 낱말 부적절 | 수익 인식 기준에 맞지 않아 「중단」되었어야 → sustained ⑤ | scarcely(④) 부정어 함정 | T-05 | ⑤ |
| 선택18 (2.3) | transcript L206–210; p08 | 관리자의 피드백 — 성격 대신 행동 | 빈칸(동명사 한 단어) | instead suggest more acceptable ways of ___ → performing ① | 개인화(④) 연상 | T-06 | ① |
| 선택19 (2.5) | transcript L211–217; p09 | 수면 중 지각 단절 | 빈칸(특성 서술) | 자극에 반응하지 않음 → ② | 정반대 ③ | T-06 | ② |
| 선택20 (3.1) | transcript L218–225; p09 | 진료 지침의 한계 | 빈칸(지침의 성격) | 전문가가 연구를 선별 → 편향·주관 판단 포함 ② | 부작용(⑤) 세부 연상 | T-06 | ② |
| 선택21 (2.4) | transcript L226–227; p10 | 리더십 — 평범한 출발 | 무관 문장 | 교육 리더의 일상 업무 ③ 이탈 | 같은 leader 소재 | T-09 | ③ |
| 선택22 (2.5) | transcript L228–229; p10 | 정보 비대칭 — 판매자 정보 은닉 | 무관 문장 | 제조사의 품질 조정 ② 이탈 | 중고차 소재 연속 | T-09 | ② |
| 선택23 (2.5) | transcript L230–238; p10 | 농업의 정의 | 순서 배열 | A(오래된 활동) → C(오늘날·도전) → B(지속 가능 해법) → ① | (C) However의 위치 | T-07 | ① |
| 선택24 (2.5) | transcript L239–247; p10 | 극한 환경 개념의 상대성 | 순서 배열 | C(우리에게만 극한·선인장) → B(Nor 펭귄) → A(Rather 생물 관점) → ⑤ | Nor·Rather 연결어 순서 | T-07 | ⑤ |
| 선택25 (2.5) | transcript L248–260; p11 | 이야기 몰입과 불신의 유예 | 요약 (A)(B) | engaged / identify → ⑤ | immersed/overlook(③) 방향 반전 | T-10 | ⑤ |
| 선택26 (3.2) | transcript L261–274; p11 | 과학의 다중 가설 | 요약 (A)(B) | various / dispute → ② | few(⑤) 반대 | T-10 | ② |
| 서답4 (5) | transcript L275–282; p12 | <phrases> 목록 + 5문장 빈칸 | 어형 변화 빈칸 | thanks to / figure out / in advance / look forward / aptitude (공식 키, (d) am looking forward 인정) | 시제·형태 변화 누락 | W-02 | thanks to / figure out / in advance / look forward / aptitude |
| 서답5 (5) | transcript L283–295; p12 | Wings and Motors 동아리 광고 + 질문 [A] | 영어 질문에 완전한 문장으로 답 | They take part in an annual airplane and car race. (작성자 모범답) | 광고 문구 그대로 「Fly high」 인용 | W-03 | They take part in an annual airplane and car race. |
| 서답6 (5) | transcript L296–309; p12 | Burning Fire 동아리 광고 + 질문 [B] | 영어 질문에 완전한 문장으로 답 | Anyone who can sing or play an instrument can apply. (작성자 모범답) | 활동 시간(after school)으로 답함 | W-03 | Anyone who can sing or play an instrument can apply. |
