---
actor: solve-back-verifier
task: info-bank-R3A
target: output/261128/_verify/R3A_questions.md (37) / R3A_answers.md
status: done
updated: 2026-11-28
coverage: N(questions)=37, M(answer rows)=37 -> 37/37
hashes: questions=D48FA314...819AD6, answers=1006D1E9...78B0B (SHA256 prefix/suffix)
---

| no | 범위 | state | 산출물 | 비고 |
|----|------|-------|--------|------|
| S1 | CM-03~TR-06 (10) | my-answers-fixed | 내 답: CM-03 ① / CM-06 ④ / CM-09 ② / CM-12 ③ / CM-16 ABACA,1 / CM-18 17,12 / CM-22 17비트,79% / CM-24 57%,29% / CM-25 ④ / TR-06 ② | 답지 대조 전 |
| S1 | CM-03~TR-06 (10) | compared | 10/10 일치, 해설 중간식 전부 재유도 일치. 판정: 10 PASS (CM-25 해설에 ④ 정답 근거 문장 없음=경미) | 교과서 p.51 공식 (1-압축/원본)x100, p.53 허프만 설명 원문 확인 |
| S2 | TR-08~SU-07 (10) | my-answers-fixed | 내 답: TR-08 SECRET / TR-09 정보과학 / TR-11 ③ eaptnl / TR-19 HPOYNT(키 2-4-6-1-3-5) / TR-20 암에시간업수정보움배호를 / TR-22 ⑤ / SU-02 CRR / SU-03 THE,ZNK / SU-04 1,A / SU-07 12,25 | 답지 대조 전 |
| S2 | TR-08~SU-07 (10) | compared | 10/10 일치, 해설 중간식(TR-19 역키 4-1-5-2-6-3, TR-22 검산 터데화이호암→데이터암호화 포함) 재유도 일치. 판정: 9 PASS + SU-03 주의(발문 '같은 키로 한 번 더 암호화한 결과'의 대상이 WKH인지 복호화 결과 THE인지 이중 해석 — THE를 암호화하면 WKH) | p.64 CAESAR→RASEAC, p.60 이중 전치 규칙 확인 |
| S3 | SU-17~SE-02 (10) | my-answers-fixed | 내 답: SU-17 ② Zay X / SU-22 CODE / SO-12 10,5 / SO-16 [1, 1, 2, 3] 1 / SO-22 ③ / SO-23 [1, 2, 3, 3] 4 / SO-25 9,7,3 / SO-27 9 5 / SO-28 ③(ㄱㄴㄹ; 삽입 앞비교 8, 뒤비교 9) / SE-02 ① | 답지 대조 전 |
| S3 | SU-17~SE-02 (10) | compared | 10/10 일치. 해설 중간 단계(SO-12 회차별 교환 3·2, SO-16 '<'이면 2번, SO-23 '>'이면 3번, SO-27 회차별 3·1·1, SO-28 1+2+2+3=8) 전부 코드 재실행으로 일치. 판정: 10 PASS | p.104~106 교과서 그림: 버블 10비교6교환, 선택 10비교4교환, 삽입(앞에서 비교) 7비교6교환 확인 |
| S4 | SE-08~MO-12 (7) | my-answers-fixed | 내 답: SE-08 4 / SE-15 31 / SE-16 50,75,62,68,71,73 / NW-19 ⑤ / NW-22 컴퓨팅 / NW-23 ② / MO-12 ② | 답지 대조 전 |
| S4 | SE-08~MO-12 (7) | compared | 7/7 일치, 해설 중간 단계(SE-08 17→29→37→31, SE-15 31→15→7→3→1, SE-16 범위 축소열) 재실행 일치. 판정: 6 PASS + NW-19 주의(최고 표기 대비 교과서 키워드 직접 대응으로 풀림; 50 m 거리 조건이 정답 결정에 불필요) | p.12~13 NFC 10cm/지그비 300m·장애물/블루투스 10m·저전력, p.12 버스 도착 정보 순서, p.63 대칭·비대칭 확인. 코드 최고 기준은 corpus/EX-info-20252F 선택8·17, 단답3·7 대조 |

집계: 분모 37 / 검토 37 / 답 일치 37 / PASS 35 / 주의 2 (SU-03, NW-19) / FAIL 0

NEXT: 완료 — 회신 송부
