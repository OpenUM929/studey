---
actor: solve-back-verifier
task: info-bank-S2
target: output/261128/_verify/S2_questions.md (45 items: TR 23, SU 22) vs S2_answers.md (45 rows)
status: done
updated: 261128
---

| no | 범위 | state | 산출물 | 비고 |
|----|------|-------|--------|------|
| 0 | coverage | done | - | questions N=45 (TR-01..23, SU-01..22); textbook g07/g08/g09/g11/g12 read |
| 1 | TR-01..TR-12 blind | done | answers fixed before opening key | 01②, 02①, 03②, 04②, 05③, 06 ISEML, 07②, 08 TERCES, 09 STAR, 10①, 11① lntpae, 12② |
| 2 | TR-13..TR-23 blind | done | answers fixed | 13③ LHEOL, 14②, 15 TRECSE (gather; scatter=ETRECS, 발문 단서 없음 주의), 16① STAR, 17① CDEAB, 18② ㄱㄷ, 19 3-5-1-4-2-6 (unique), 20 실암습호수정업보 (scatter=호습암실보업정수, 단서 없음 주의), 21 NIPRNOTYCE, 22① 2-4-1-6-5-3 (②는 교과서 '동일 키' 복호화 근접 오답), 23① TDAEAKY |
| 3 | SU-01..SU-22 blind | done | answers fixed | 01①, 02 FDW, 03 ALGO, 04 AB, 05①, 06③, 07 ABC, 08①, 09 FGMT, 10②, 11①, 12①, 13④, 14① XYZ (음수 % 지식 필요 주의), 15 5, 16①, 17① Iello, 18 LIKE, 19 YNNJC (음수 %), 20 HFNOS (TR-13 ⑤와 동일 문자열), 21④, 22 NVVK |
| 4 | compare + 해설 재계산 | done | return only | M=45; 답 45/45 일치; 해설 중간단계 결함 0; 주의 7 (TR-13·15·20·23, SU-14·19·20); FAIL 0; gate HOLD |

NEXT: none (run complete; report returned to caller)
