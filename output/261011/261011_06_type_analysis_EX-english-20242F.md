---
class: proposal
author: 메인 루프 (Claude Code = claude-opus-5-5, opus-only) — type-proposer 지침
independence: author-selfcheck
unit: EX-english-20242F (2024-2F 영어, 2015 개정 세대 — 선택 24 + 서답 5, 100점)
scope: full — 29/29
intake: analysis/refine/261011_EX-english-20242F_intake_audit.md PASS
gate: output/261011/261011_english_20242F_gate.json (pass)
data: output/261011/261011_english_20242F_assignments.json
answer_key: origin_data/2024_2학기_1학년_기말/2학기 기말고사 1학년 선택형정답.pdf(영어 열) · 서답형정답.pdf(서2·서4). 서1·서3·서5는 키 미공개 — 표의 해당 정답은 작성자 풀이
---

# 영어 2024 2학기 기말 — 문항별 유형 분석

## 0. 대조

N 29 = M 29, 배점 70+30=100. 선택형 24문항은 전부 기존 T 유형, 서답 5문항 중 4문항 기존 W, 1문항 신규 후보.

| 유형 | 문항 | 수 |
|---|---|:-:|
| T-01 제목 | 6·7·22 | 3 |
| T-02 일치·불일치 | 2·24 | 2 |
| T-03 함축·개념 사례 | 1·8·16 | 3 |
| T-04 어법 | 13·14 | 2 |
| T-05 어휘 | 11·12·23 | 3 |
| T-06 빈칸 | 3·4·5·20·21 | 5 |
| T-07 순서 | 17·18 | 2 |
| T-08 삽입 | 10 | 1 |
| T-09 무관 | 9 | 1 |
| T-10 요약 | 19 | 1 |
| T-12 복수 지문 | 15 | 1 |
| W-02 어휘 빈칸 | 서답4 | 1 |
| W-03 내용 정리·찾아 쓰기 | 서답1·2·3 | 3 |
| **NEW-EN-b** 상황→영어 관용구 산출 | 서답5 | 1 |

## 1. 배정 근거·경계

- **16번 → T-03**: 밑줄 개념(Streisand effect)의 정의를 복원한 뒤 새 사례 5개의 적합 여부를 판정한다. 카탈로그 T-03의 261007 관측 하위형 「밑줄 의미를 새 사례 적합/부적합으로 검증」(2025-2M 선택1·10)과 같은 골격이다. 이 하위형의 회차 간 재관측(2024-2F)이 된다.
- **15번 → T-12**: [A] 이론으로 [B] 사례를 분석한 진술의 정오. 두 지문을 묶어 판단하므로 T-12. 「이론 → 사례 적용」 방향은 T-12 안의 하위 축으로 기록한다.
- **서답3 → W-03**: (A)는 제시어 재구성 영작이지만 **문법 필수 지시가 없어** 카탈로그 W-01 전제(판정 10-Q2)에 따라 W-01이 아니다. (B)(C)는 본문 연속 단어 찾아 쓰기. 한 문항 안에 「제시어 재구성 + 찾아 쓰기」가 섞인 형태로 기록한다.
- **서답1 → W-03**: 두 지문 (A)(B)를 가로질러 찾아 쓰기. (4)는 2점짜리 구 단위 추출.
- **서답5 → 신규 후보 NEW-EN-b** (ID 미발부): 시나리오를 읽고 제시 단어 1개가 들어간 **영어 관용구(속담) 산출**. 지문 근거 추출(W-03)도, 어휘 목록 빈칸(W-02)도 아니다 — 답이 지문 밖 관용 표현 지식이다. 라벨 a는 2026-1F 단답3 미발부 후보(요약문 어휘 교정)에 P5에서 붙이기 위해 비워 둔다. 1문항이라 변형 축 0.
  ⚠️ **기출 1회·2015 세대** — 현행 공통영어에서 재출제 확인 전까지 범위 검토 필요.

## 2. 추세 (같은 해 2024-2M 대비, 2015 세대 안의 비교)

- 2024-2M(카탈로그 반영분)과 같이 선택형은 T-01~T-10 고른 배치. 기말에서 **빈칸 T-06이 5문항으로 최다**, 함축 T-03은 사례 판정형(16)이 더해졌다.
- 서답형은 30점 5문항으로 **문법 필수 조건 영작(W-01)이 없다** — 「W-01 1문항 이상 고정 배치」 조합 가이드(25기말 근거)는 2024-2F에는 맞지 않는다. 대신 지문 찾아 쓰기(W-03) 3문항과 관용구 산출 1문항.
- 배점 2.5~3.5, 최고 3.5는 순서 배열(17), 3.4 순서(18), 3.3 함축(8)·빈칸(20). 고배점 = 연결 단서 추적형.

## 3. 열린 문제 (분석 누락 아님)

1. **선택 2 — 복수 불일치 의심**: 지문은 연 37,000명 사망, 선택지 ②는 「hundreds of thousands of people annually」로 지문과 다르다. 학교 키는 ④(신약 발견 「accelerated」)만 정답. 정답 정정 공지 확인 전까지 **대표 예시·재출제 모델에서 제외**한다.
2. 서답1·3·5 정답은 공식 키 미공개 — 위 작성자 풀이는 채점 허용 범위를 확정하지 않는다.

## 4. 문항별 해부

| 문항·배점 | 근거 | 주어진 것 | 요구 행동 | 풀이 골격 | 함정 | 유형 | 정답 |
|---|---|---|---|---|---|---|---|
| 선택1 (2.6) | transcript L51–62; p02 | 항생제 내성균 대책 글 끝 문장 밑줄 | 밑줄 문장의 함축 의미 | 앞의 대책 나열 → "The alternative"=대책을 안 할 경우 → ⑤ | "alternative"를 대안적 사고로 직역(③) | T-03 | ⑤ |
| 선택2 (3.1) | transcript L63–75; p02 | 슈퍼버그 2단락 설명문 | 불일치 선택지(환언형 긴 선택지) | 선택지별 단락 대응 → 신약 발견 "tapered off" ↔ "accelerated" → ④ | 37,000명을 "hundreds of thousands"로 바꾼 ②도 오류처럼 보이나 키 ④ — 선택지 내 수치 왜곡 2개(관측: 학교 키 단일 ④) | T-02 | ④ |
| 선택3 (2.7) | transcript L76–87; p03 | 창의성·정신질환 공통 행동 연구 | 빈칸(행동 특성 명사구) | 뒤 "In other words" 환언(과제 중 추가 정보 차단 불가) → ④ | 정반대 ③(억제 능력), 결론부 "opening the floodgates"만 보고 ⑤ | T-06 | ④ |
| 선택4 (2.7) | transcript L88–100; p03 | farmers/bakers 보상 실험 | 빈칸(실험 결과 문장) | 희망이 예측에 영향 + "The others ... the opposite" → 한 집단의 희망=예측 → ② | 농부·제빵사 방향 역전(⑤) | T-06 | ② |
| 선택5 (2.9) | transcript L101–114; p04 | 의인화 지각 편향 진화 설명 | 빈칸(결론 문장) | Therefore 앞: 모호한 대상에 의도 부여 → ③ | 도덕·상상 등 소재 연상 선택지 | T-06 | ③ |
| 선택6 (2.5) | transcript L115–126; p04 | 맹아 미소와 사회적 피드백 | 제목 | 타고난 미소 + 피드백이 유지 → ⑤ | 주객 전도 ①(미소가 피드백 강화) | T-01 | ⑤ |
| 선택7 (3.1) | transcript L127–138; p04 | 고차원계·canalization | 제목 | 가능 상태가 소수로 수렴해 안정 → ① | 용어 canalization을 넣은 ③(worsen 왜곡) | T-01 | ① |
| 선택8 (3.3) | transcript L139–150; p05 | 기후 소설 장르 소멸 | 밑줄 함축 | 모두가 겪으면 상상적 거리 소멸 → ⑤ | ①(진부해져 가치 없음) 과잉 해석 | T-03 | ⑤ |
| 선택9 (2.7) | transcript L151–157; p05 | 디지털 vs 언어적 은유 | 무관 문장 | 대조 흐름(수동 vs 능동) 속 ③ 기술이 언어 은유의 기반 — 일반론 이탈 → ③ | 소재(technology·metaphor)가 같은 문장 | T-09 | ③ |
| 선택10 (2.5) | transcript L158–167; p05 | 제도적 지지와 집단 간 접촉 | 문장 삽입 | however + "with" ↔ 앞 "Without institutional support" → ④ | ③ 뒤 Without 문장과의 대조 단서 놓침 | T-08 | ④ |
| 선택11 (2.6) | transcript L168–182; p06 | 렉틴의 해악 | (A)(B)(C) 어휘 짝 | 방해/과다/치명적 → ① | 부정 문맥 반전(facilitate·immune) | T-05 | ① |
| 선택12 (2.5) | transcript L183–189; p06 | 물 위기는 정치적 | 밑줄 낱말 부적절 | "There is no need for a crisis ... but we have one" → doing little → ③ | 앞의 not inevitable 이중부정 처리 | T-05 | ③ |
| 선택13 (2.5) | transcript L190–196; p06 | 협력자의 사회적 이익 | 어법 오류 | 대동사: are perceived ... than those who do not → ⑤ are 오류 | ③ 사역 had+원형, ④ 수동 were given을 오류로 | T-04 | ⑤ |
| 선택14 (2.7) | transcript L197–204; p06 | 흡인과 기침 반사 | 어법 오류 | materials(복수) 지칭 → themselves → ③ | ⑤ 분사구문 propelled | T-04 | ③ |
| 선택15 (3.2) | transcript L205–220; p07 | [A] 사후 정보 기억 통합 이론 / [B] 목격자 사례 | [A]로 [B] 분석 중 옳지 않은 것 | ④ "recollection can influence the media" 인과 역전 → ④ | 두 지문 정보 교차, 인과 방향 뒤집기 | T-12 | ④ |
| 선택16 (3) | transcript L221–232; p08 | Streisand effect 정의·유래 | 밑줄 개념에 해당하지 않는 사례 | 억압 시도→역효과 확산이 핵심 → ③ 의도된 신비 마케팅은 억압 아님 → ③ | 결과(관심 증가)만 같으면 해당으로 봄 — 「의도와 반대」 조건 누락 | T-03 | ③ |
| 선택17 (3.5) | transcript L233–246; p08 | genius 어원 | 순서 배열 | talent → (B) essence of this talent → (C) invention·Kant → (A) Hence 귀결 → ③ | Hence의 귀결 대상 | T-07 | ③ |
| 선택18 (3.4) | transcript L247–260; p08 | 발견의 가치=정보를 앞당긴 가치 | 순서 배열 | (C) 가치 정의·첫 발견 → (A) Yet 곧 풀렸을 문제 → (B) latter case → ④ | "the latter case"의 지시 대상 | T-07 | ④ |
| 선택19 (2.9) | transcript L261–278; p09 | 공정한 세상 믿음 실험 | 요약 (A)(B) | 희생자 특성 탓 + 합리화 → ① | (A)만 맞는 trait/combat ④ | T-10 | ① |
| 선택20 (3.3) | transcript L279–293; p09 | 곰보버섯 채집의 미적 경험 | 빈칸(명사구) | 실용 목적과 즐거움의 조화 → ② | "selfless absorption"과 혼동해 ① | T-06 | ② |
| 선택21 (3.2) | transcript L294–308; p10 | 외생변수 통제 필요성 | 빈칸(관계절) | 조작 안 하면 두 집단이 우연히 다른 변수 탓 → ② | ①(공유하는 변수) 정반대 | T-06 | ② |
| 선택22 (3.2) | transcript L309–319; p10 | 인간 가축화 가설(22-23 공유) | 제목 | 두개골 변화+사회성 진화 → ② | 가축화 주체를 인간→동물로 ③④ | T-01 | ② |
| 선택23 (2.8) | transcript L320–326; p10 | 같은 지문 (a)~(e) | 어휘 부적절 | 사교적일수록 짝짓기 성공 → (d) reluctant → willing/able → ④ | 앞뒤 문장의 생존 논리 연결 | T-05 | ④ |
| 선택24 (3.1) | transcript L327–344; p11 | [A] 창의성-정신질환 논쟁 (서답1 공유) | 불일치 | 최신 연구: 연결 약하지만 "worth pursuing" ↔ ③ discouraging → ③ | ① 30명의 80%=24 수치 환산을 오류로 의심 | T-02 | ③ |
| 서답1 (6) | transcript L345–351; p11 | (A) 창의성-정신질환 / (B) false-cause 사례, 저자 발화 빈칸 5개 | 두 글에서 찾아 쓰기(부분점수) | (1) false-cause (2) shorter life expectancy (3) creativity/creative artists (4) don't fit in with societal norms and tend to think and act differently (5) arts — 작성자 풀이(공식 키 미공개) | (4)를 일부만 옮김, (3) 대상 범주(사람/특성) 혼동 | W-03 |  |
| 서답2 (4) | transcript L352–369; p12 | 슈퍼버그 원인 설명문 + 정리표 | 표 빈칸 한 단어 본문 그대로 | (A) drug-resistant (B) inappropriate/unnecessary (C) complete (D) non-therapeutic — 공식 키 | 형태 변형(completing), 동의어 사용 | W-03 |  |
| 서답3 (8) | transcript L370–381; p13 | 청소년기 영향·정신적 경직 글 + 요약문 | (A) 제시어 재구성 (B)(C) 연속 단어 찾아 쓰기 | (A) being open to novel ideas in adolescence (B) mental rigidity (C) sense of superiority — 작성자 풀이 | (A) 단어 추가·be 형태, (C) creeping 포함 여부(3단어 연속) | W-03 |  |
| 서답4 (6) | transcript L382–390; p13 | Vocabulary 8개 구동사 | 문장 빈칸 + 어형 변화 | (1) prevent (2) jaywalking (3) make way for — 공식 키 | while 뒤 -ing, to 부정사 원형 | W-02 |  |
| 서답5 (6) | transcript L391–403; p13 | 시나리오 2개 + 단어 목록 8개(horse 등) | 상황에 맞는 영어 관용구 산출 | (1) You can lead a horse to water, but you can't make it drink. (2) Keep your friends close and your enemies closer. — 작성자 풀이 | 관용구 일부만 씀, 상황 불일치 관용구 | NEW-EN-b |  |
