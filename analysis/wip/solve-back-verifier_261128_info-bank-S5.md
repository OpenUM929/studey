---
actor: solve-back-verifier
task: info-bank-S5
target: output/261128/_verify/S5_questions.md (46: BF 15 + FN 16 + DI 15)
status: done
updated: 261128
---

Coverage: N(questions)=46 (BF 15 / FN 16 / DI 15), M(answer key distinct IDs via grep -o)=46 (BF 15 / FN 16 / DI 15) -> match.
Answers fixed BEFORE opening S5_answers.md (blind phase, slices 1-3; python exec of each code block, option match exactly-one checked).

| no | 범위 | state | 산출물 | 비고 |
|----|------|-------|--------|------|
| 1 | BF-01~15 맹목 답 고정 | done | 01① 02② 03⑤ 04③ 05③ 06⑤ 07④ 08② 09① 10② 11=[95, 91, 88] 91 12=[1, 3, 4] 3 1 13③ 14=[8, 8, 5, 3] 5 0 15=[3, 1, 2] True | 범위주의: BF-01 sort() None·인자평가순서, BF-11/15 sorted(reverse=True), BF-13 b[-1]; BF-15 두번째 출력 항상 True |
| 2 | FN-01~16 맹목 답 고정 | done | 01② 02④ 03⑤(실출력 'hi hi hi ' 끝공백) 04② 05① 06④ 07④ 08④ 09③ 10③ 11③ 12=19 8 13=1231 14=12 11 15=-2 16=[2, 4, 6] | FN-04 None 출력 근거 미확인; FN-14 호출 11회; FN-16 helper 8회 |
| 3 | DI-01~15 맹목 답 고정 | done | 01④ 02③ 03② 04① 05⑤ 06⑤ 07④ 08④ 09③(KeyError) 10={'b': 1, 'a': 3, 'n': 2} 11② 12① 13=24 14=XZM UOMT 15=kim 3 | DI-12 리스트+리스트·[-1] 근거 없음; DI-14 최고 표기 약함; DI-15 kim/lee 동률 3 |
| 4 | 작성자 답·해설 대조 | done | 답 46/46 일치, 선택형 33문항 모두 일치 선지 정확히 1개. 해설 중간식 결함 0 (FN-14 부분 호출수 3/2/6/3/4/11, FN-13, FN-15, DI-13, BF-11/13/14 재계산 일치) | 주의 7: BF-01·BF-11·BF-13·BF-15·FN-04·DI-12(범위), BF-15·DI-14(난이도). 세트: 정답위치 ①5 ②7 ③8 ④8 ⑤5, FN-06~08 ④연속·FN-09~11 ③연속; 방법 힌트 짝 DI-10→DI-15, BF-12→BF-15, DI-05→DI-13 |

Gate: PASS (정답·해설 결함 0) — 주의 7건은 범위·난이도 결정 사항으로 회신
NEXT: 없음 (완료). 수정 후 재검증 시 주의 7건 수정분만 재풀이.
