---
actor: solve-back-verifier
task: info-bank-S4
target: C:\dev\study\output\261128\_verify\S4_questions.md (59: VA16 IF12 LP16 LI15)
status: done
updated: 261128
---

Coverage: N(questions)=59 (VA16/IF12/LP16/LI15), M(answers unique IDs)=59 (VA16/IF12/LP16/LI15) -> 59/59, split match.
Method: all snippets exec'd via python stdin (no files); option matching by exact string.

| no | 범위 | state | 산출물 | 비고 (내 답, 해설 열람 전 고정) |
|----|------|-------|--------|------|
| 1 | VA-01~16 | answers-fixed | (this file) | VA-01 ② / 02 ③ / 03 ③ / 04 ⑤ / 05 ③ / 06 ④ / 07 ② / 08 ⑤ / 09 1 / 10 ① / 11 ① / 12 ④ / 13 ③ / 14 ⑤ / 15 `True 5.0` / 16 ② — 선택형 전부 일치 선택지 정확히 1개 |
| 2 | IF-01~12 | answers-fixed | (this file) | IF-01 ③ / 02 ⑤ / 03 ② / 04 ① / 05 ⑤ / 06 ④ / 07 ② / 08 ④ / 09 ② / 10 5 / 11 CBA / 12 ⑤ |
| 3 | LP-01~16 | answers-fixed | (this file) | LP-01 ③ / 02 ① / 03 ④ / 04 ③ / 05 ② / 06 ④ / 07 ③ / 08 ⑤ / 09 ② / 10 ④ / 11 9 / 12 ③ / 13 8 / 14 19 / 15 10 / 16 ① |
| 4 | LI-01~15 | answers-fixed | (this file) | LI-01 ③ / 02 ③ / 03 ② / 04 ④ / 05 ④ / 06 ⑤ / 07 ③ / 08 ① / 09 ③ / 10 ② / 11 ④ / 12 ④ / 13 `[3, 7] 10` / 14 `9 (0, 2)` / 15 `[10, 4, 6, 1, 3, 5]` |
| 5 | 범위·난이도·세트 | done (answers 미열람 상태) | (this file) | 범위 근거 없음 후보: VA-03 type() / VA-06 sep= / VA-10 not / VA-11·LP-08 문자열*반복 / LP-02 str() / VA-08·IF-11·LI-08·LI-12·LI-15 슬라이스 step / IF-07 문자열 비교·연쇄비교 / LI-12 list(str)·join / LI-14 튜플. 최고 13개 중 기말8·17·단답3·4·7·Quiz11·14 수준 충족: LP-13·LP-15·LP-16만; 나머지 10개 과대 후보. 정답위치(선택 48): ①6 ②10 ③13 ④11 ⑤8 |
| 6 | 대조(S4_answers.md 열람) | done | (this file) | 답 59/59 일치, 해설 중간식 전수 재계산 이상 0 (대체경로 확인: VA-02 64, IF-05 elif→1, LI-14 >=→(1,1), LI-12 교환 전 PTO). IF-07 해설의 '교과서 치환 암호 코드' 인용은 제공 자료로 확인 불가. 최종: 분모 59 / 검토 59 / PASS 39 / 주의 20 / FAIL 0 -> HOLD(주의 처리 결정 필요) |

NEXT: 없음(완료). 반환 보고서로 전달.
