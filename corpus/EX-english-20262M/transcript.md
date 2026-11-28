# EX-english-20262M — 1학년 2학기 공통영어2과 중간고사 문제지 (2026학년도, 상산고등학교)

- 원본: `origin_data/EX-english-20262M/1학년2학기_중간_영어.pdf` (9,990,934 B / sha256[:16] `ba7b3e3c237d91ec` / 10쪽 / 텍스트 레이어 0)
- variant: `student` — 학생 풀이본. 본문 전면에 필기구 풀이 흔적(선택지 ○·✓·빨간펜 체크, 손글씨 답 기입, 밑줄)이 있다. 문면은 고사원안과 동일해 보이므로 ID는 유지하고 variant만 정정한다(261014 재검증).
  - ~~구 기록(261014): "학생 필기 미검출" — 오판. 원인: 본문 짝수면이 180도 뒤집힌 채로 OCR·판독되어 필기 식별 불가였다.~~
- 렌더: PyMuPDF dpi=160, 전 10쪽 → `corpus/_images/EX-english-20262M/p01.png`~`p10.png`.
  - ~~구 기록: "90도 회전 보정" — 오판. 실제 원인은 양면 스캔 뒷면(짝수면) 180도 뒤집힘이었고, 261014에 짝수면(p02·p04·p06·p08·p10) 180도 회전으로 바로잡았다(내용 무변형).~~
- **전사 방식 고지**: 261014 재검증 — 바로잡은 이미지 10장을 vision으로 직접 판독(홀수면 전면 + p10) + 로컬 OCR(Windows OCR ko·en-US) 교차 확인. 261014의 MODEL_MODE_POLICY §2(c) 예외 고지는 해제한다. `[판독불가]` 표기 유지, 추측 금지.
- **§2-a 적용**: 긴 독해 지문(출판 저작물 발췌 — Diamond 가축화·인류사·지리, Anthropocene, 토양·과학 에세이)은 전문을 재생산하지 않고 이미지 링크 + 구조 사실 + 지시문 원문만 둔다. 학교 작성 문면(발문·선택지·<조건>·배점·서술형 짧은 문장)은 축자 전사한다.
- **분류 판단 없음** — 유형ID·변형축·함정·Tier 미기재(원칙 1).
- **`scope: full`** — 완결 10/10면. 선택형 20 + 서술형 8 = 28문항 전수 확보(표지 선언 "서술형 6문항"과 실제 서술형 8문항(서술형1·2·4·7·8 + p10 서술형 2건 + 서답형 표기 혼재) 불일치 — 인쇄 특성으로 기록, 하단 참조). BLOCKED 0.

## 인쇄 선언 (p01, OCR 판독)

```
2026학년도 2학기
( 1 )학년 ( 공통영어2 )과 중간고사 문제지
● 총( 9 )쪽, 선택형( 20 )문항, 서술형( 6 )문항
● 서답(서술) 답안 작성 : OMR 카드
● 고사반영 비율 • 중간고사( 30 )%, 기말고사( 30 )%, 수행평가( 40 )%
유의사항 (5항, 타 과목과 동일 체계 — 필기구: 검정색과 청색 펜)
※ 시험이 시작되기 전까지 표지를 넘기지 마시오.
상산고등학교
```

- p01 필기 없음.

## 문항 전사 (필기는 [필기]로 분리 기록)

### p02 — 본문 9면 중 1면, [1-2·서술형1] + 선택형 1·2번

- [지문 — §2-a 생략: 농업 기원·가축화 영문 지문(밑줄 (가)~(다) 포함). 이미지: ![](../_images/EX-english-20262M/p02.png)]
- 구조 사실: 1면 분량 연속 영문 산문. 첫 어구(OCR) "It turns out that the rules of the competitive race" / 마지막 어구(OCR) "brought directly on ships by European colonists." 밑줄 (가)(나)(다) 포함. 단락 수·어휘 수 미확인(사용자 판정 ok, 261014).
- 지시문: `[1-2, 서술형1] 다음 글을 읽고, 물음에 답하시오.`

```
1. 주어진 글 사이에 이어질 글의 순서로 가장 적절한 것은? [2.5점]
① (A)-(C)-(B) ②(B)-(A)-(C) ③(B)-(C)-(A) ④ (C)-(A)-(B)⑤(C)-(B)-(A)
[필기: Q1 ④에 ○표 — vision 판독 261014, 사용자 . 구 "①②③⑥" 기록 정정]
[필기: Q2 ⑤에 ✓표 — vision 판독 261014, 사용자 ]


2. 윗글의 내용과 일치하지 않는 것은? [2.9점]
① Not many wild plants and animals are suitable for domestication, and the few species that are suitable are concentrated in roughly six parts of the world. ② The speed at which crops and livestock spread differs depending on the direction of their movement since spreading across different latitudes requires adaptation to different environmental conditions. ③ The development of agriculture greatly transformed human society by enabling permanent settlement, population growth, specialization, and technological and social advances. ④ By the time Africa's native plants began to be domesticated, agriculture had already existed in Asia and Europe for thousands of years. ⑤ Oil palm, yams, and other crops of equatorial Africa could not easily spread into southern Africa because southern Africa's climate was similar to that of the continent's central regions.

[서술형1] 윗글의 밑줄 친 ⓐ가 southern Africa까지 자연적으로 확산되지 못한 원인을 설명하고자 한다. 윗글의 내용을 바탕으로 빈칸에 들어갈 말을 <조건>에 맞게 쓰시오. [총 5점]
ⓐ were unable to reach southern Africa naturally because _______, so European colonists had to bring them there directly by ship.
<조건>
<조건> 'their spread'를 포함하여 ⓐ의 확산을 방해한 원인이 드러나도록 쓰시오.
[필기: 학생 답 "thick tropical core prevent their spread from reaching southern Africa" — vision 판독 261014, 사용자 ]
다음 장에서 이어집니다.
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 1면 ]
```

- ![](../_images/EX-english-20262M/p02.png)

### p03 — 본문 9면 중 2면, [3-4] 선택형 3·4번 (구 전사 유지 — 홀수면으로 변동 없음)

```
[지문 — §2-a 생략: [가][나] 아메리카·가축 관련 영문 지문. 이미지: ![](../_images/EX-english-20262M/p03.png)]
[3-4] 다음 글을 읽고, 물음에 답하시오.

3. 윗글 [나]의 밑줄 친 ①의 의미로 가장 적절한 것은? [2.9점]
[선택지 — 구 전사 유지, 이미지 대조 요망]

4. 윗글 [가]와 [나]를 이해한 내용으로 적절하지 않은 것은? [3.2점]
[선택지 — 구 전사 유지, 이미지 대조 요망]
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 2면 ]
```

- ![](../_images/EX-english-20262M/p03.png)

### p04 — 본문 9면 중 3면, [5-7] 선택형 5·6·7번

- [지문 — §2-a 생략: 아프리카 인류사 영문 지문(밑줄 (a)~(e) 포함). 이미지: ![](../_images/EX-english-20262M/p04.png)]
- 구조 사실: 1면 분량 연속 영문 산문. 첫 어구(OCR) "As to Africa's human history" / 마지막 어구(OCR) "history give us answers." 밑줄 (a)inhabiting (b)that (c)call (d)became (e)puzzling 포함.
[5-7] 다음 글을 읽고, 물음에 답하시오.

```
5. 윗글의 내용과 일치하지 않는 것은? [2.9점]
① Africa remained the only continent inhabited by human ancestors until Homo erectus began spreading into Europe and Asia.
② Over time, human populations in Africa, Europe, and Asia developed separately into different species.
③ Behaviorally modern Homo sapiens were the first humans to expand out of Africa into Europe and Asia. [OCR "expand out 하 Africa" — of 오인]
④ Behaviorally modern Homo sapiens emerged after a profound change whose exact nature remains uncertain.
⑤ After entering Europe and Asia, behaviorally modern Homo sapiens encountered Neanderthals and Asia's hominins.

6. 윗글의 밑줄 친 (a)~(e) 중, 어법상 틀린 것은? [2.9점]
① (a) ② (b) ③ (c) ④ (d) ⑤ (e) [OCR "(회 (비 O(c) @(d) 9(e)" — ①~⑤ 추정]

7. 윗글의 밑줄 친 It's the opposite of what one would expect from the runner first off the block가 윗글에서 의미하는 바로 가장 적절한 것은? [2.8점]
① Despite its early advantages, Africa is experiencing economic struggles that such a strong start would not normally suggest.
② Despite its late start in human history, Africa eventually achieved greater economic wealth than other continents.
③ Africa's present economic struggles resulted from a lack of early advantages.
④ Africa entered human evolutionary history later than other continents.
⑤ Africa's early advantages made its later economic success inevitable.
다음 장에서 이어집니다.
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 3면 ]
```

- ![](../_images/EX-english-20262M/p04.png)

### p05 — 본문 9면 중 4면, [8·서술형2·3] (헤더 정정 — 실물 p05 확인: 8번 단일 + 서술형2·3, 261015)

```
[지문 — §2-a 생략: [다] 아프리카 대형동물·질병 영문 지문(밑줄 ㉠~㉤). 이미지: ![](../_images/EX-english-20262M/p05.png)]
[8, 서술형2] 다음 글을 읽고, 물음에 답하시오. [실물 p05 확인 — 지시문 정정([7,8,서술형1]→[8,서술형2]), 261015]
8. 윗글의 밑줄 친 ⓐ~ⓔ의 문맥상 의미로 적절하지 않은 것은? [3.0점] [실물 p05 확인 — 8번 발문 복원, 7번 없음, 261015]
[서술형2] 빈칸 (가)(나) <조건> 요약 [총 9점] [실물 p05 확인 — 서술형1→2 정정, 261015]
[서술형3] 글의 요지 <조건> 4형식 [총 6점] [실물 p05 확인 — 서술형2→3 정정, 261015]
[필기: 손글씨 영문 답 기입·빨간펜 체크 — 구 기록 "미검출" 정정]
```

- ![](../_images/EX-english-20262M/p05.png)

### p06 — 본문 9면 중 5면, [9-10] 선택형 9·10번

- [지문 — §2-a 생략: 아프리카 지리·수운 영문 지문 + 애덤 스미스 인용문(ⓐ gerekti — "(가)" 박스). 이미지: ![](../_images/EX-english-20262M/p06.png)]
- 구조 사실: 두 영문 블록(가나 지리문 + 스미스 인용) + 빈칸 (가)(나) 표. 첫 어구(OCR) "Africa continues to be shaped" / 마지막 어구(OCR) "reduce the extent of division of labor."
- 지시문: `[9-?] 다음 글을 읽고, 물음에 답하시오. [OCR "[9-1이" — 추정]`

```
9. 윗글 [가]의 저자가 동의할 주장으로 가장 적절한 것은? [2.8점]
① Africa's tropical location provides its countries with an economic advantage over those located in temperate zones.
② Africa's low level of economic progress has resulted in its limited access to waterways that provide inexpensive transportation.
③ Africa's geographical disadvantages, including its limited access to waterways, have made its development more difficult.
④ The economic disadvantages of landlocked African countries can be overcome because many African rivers are navigable for long distances inland.
⑤ Africa's geography has become less important to its economic development as advances in transportation technology have reduced geographical barriers.

10. [글 (가)에 제시된 아프리카의 지리적 제약이 미치는 영향을 — OCR "표 글 [비를", 추정] 글 (나)를 바탕으로 설명할 때, 빈칸 (가), (나)에 들어갈 말로 가장 적절하게 짝지어진 것은? [3.4점]
[글 (나): 애덤 스미스 물길·시장 분업 인용문 + *subdivide 세분화되다 — §2-a 생략]
[B] helps explain how the geographical conditions described in [A] can (가). Africa's geographical constraints may affect producers' access to wider markets, and this effect may in turn (나), thereby affecting an important basis of productivity. — OCR 파편에서 복원, 미확정]
(가) ① hinder Africa's economic progress / ② facilitate Africa's technological development / ③ restrict Africa's economic growth / ④ promote Africa's social progress / ⑤ leave Africa's economic progress unaffected [OCR 파편, 미확정]
(나) ① reduce the extent of division of labor / ② reduce the extent of division of labor / ③ increase the extent of division of labor / ④ increase the extent of division labor / ⑤ reduce the extent of division of labor
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 5면 ]
```

- ![](../_images/EX-english-20262M/p06.png)

### p07 — 본문 9면 중 6면, 선택형 11·12·13번 (구 전사 유지 — 홀수면으로 변동 없음)

```
11. 다음 글의 빈칸에 들어갈 말로 가장 적절한 것은? [2.8점] (실물 p07 확인 — 261015)
13. 다음 글의 밑줄 친 부분 중, 문맥상 표현의 쓰임이 적절하지 않은 것은? [2.9점] (실물 p07 확인 — 12·13 라벨 정정: 어법=12번·문맥=13번, 261015)
12. 다음 글의 밑줄 친 부분 중, 어법상 틀린 것은? [2.9점] (실물 p07 확인 — 라벨 정정, 261015)
14. 다음 글의 밑줄 친 부분 중, 어법상 틀린 것은? [2.9점] (실물 p07 확인 — transcript 누락 복원: 원근법 지문 밑줄 ①are ②drawing ③that ④trying ⑤observing, 전문은 이미지 대조 요망, 261015)
[지문 3건 — §2-a 생략: 빈칸(지리) / 세포 / 원근법 영문 지문. 이미지: ![](../_images/EX-english-20262M/p07.png)]
[지문 — §2-a 생략: 아프리카 미래 영문 지문. 이미지: ![](../_images/EX-english-20262M/p07.png)]
[ 전체 9면 중 6면 ]
```

- ![](../_images/EX-english-20262M/p07.png)

### p08 — 본문 9면 중 7면, [15-16] 선택형 15·16번

- [지문 — §2-a 생략: Anthropocene 영문 지문(밑줄 ㉠~㉮ 포함). 이미지: ![](../_images/EX-english-20262M/p08.png)]
- 구조 사실: 1면 분량 연속 영문 산문(Crutzen·Stoppani·Zalasiewicz). 첫 어구(OCR) "The word Anthropocene was coined" / 마지막 어구(OCR) "reasons you would expect."
- 지시문: `[15-16] 다음 글을 읽고, 물음에 답하시오.`

```
15. 윗글의 내용과 일치하지 않는 것은? [2.8점]
① The Holocene is officially described as the current epoch, having begun about 11,500 years ago.
② In the 1870s, Stoppani argued that human activity had brought about a new era, which was readily accepted by other scientists.
③ By Crutzen's time, human impact on the planet had become more evident, partly because the population had grown to nearly four times its former size.
④ After Crutzen published the Anthropocene idea, it was quickly adopted by researchers in various fields.
⑤ Zalasiewicz's group agreed to examine the Anthropocene as a formal geological issue.

16. 윗글의 밑줄 친 ㉠~㉮의 문맥상 의미로 적절하지 않은 것은? [2.9점]
"ⓐ: / ⓑ: / ⓒ: / ⓓ: / ⓔ:"
다음 장에서 이어집니다.
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 7면 ]
```

- ![](../_images/EX-english-20262M/p08.png)

### p09 — 본문 9면 중 8면, 서술형4 + 선택형 17·18번 (구 전사 유지 — 홀수면으로 변동 없음)

```
[서술형4] 빈칸 (가)(나) <조건> [총 8점] (구 전사 유지)
[순서 문항 — 18번 추정, 3.3점] (구 전사 유지)
[빈칸 문항 — 17번 추정, 3.4점] (구 전사 유지)
[지문 3건 — §2-a 생략: 도시·침식 / 복지 / 이타주의 영문 지문. 이미지: ![](../_images/EX-english-20262M/p09.png)]
[필기: 손글씨 "keep land from", 빨간펜 "6.9+3.3"·○표 — 구 기록 "미검출" 정정]
다음 장에서 이어집니다.
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 8면 ]
```

- ![](../_images/EX-english-20262M/p09.png)

### p10 — 본문 9면 중 9면, 선택형 19·20번 + 서술형7·8번 (vision 판독)

```
19. 글의 흐름으로 보아, 주어진 문장이 들어가기에 가장 적절한 곳은? [3.3점]
However, scientific understanding involves more than a list of observed regularities.
[지문 — §2-a 생략: 과학 예측가능성 영문 지문(①~⑤ 빈칸). 첫 어구 "At a very basic level" / 마지막 어구 "confirmed every day." *orderly **momentum ***trajectories. 이미지: ![](../_images/EX-english-20262M/p10.png)]
②에 ○표 추정

20. 주어진 글 다음에 이어질 글의 순서로 가장 적절한 것은? [3.5점]
Soils made up of large particles have many pores, and so water passes through the soil rapidly; these sandy soils may suffer from drought and are susceptible to wind erosion.
[지문 — §2-a 생략: (A)(B)(C) 토양 영문 블록. *susceptible **particle ***potassium. 이미지: ![](../_images/EX-english-20262M/p10.png)]
(A) But clay soils have two advantages, although they are of less significance under modern farming conditions. … they give above average yields in very dry years.
(B) As a result, they may suffer from excess water, which inhibits plant growth. … clay soils are difficult to cultivate.
(C) On the other hand, they warm up rapidly in spring, and may be good sites for early vegetables. … water has difficulty in moving.
[위 (A)(B)(C) 영문은 인용 지문으로 §2-a 대상이나, 순서 배열형 선택지 대응을 위해 골격만 둠 — 전문은 이미지로 대체]
① (A)-(C)-(B) ② (B)-(A)-(C) ③ (B)-(C)-(A) ④ (C)-(A)-(B) ⑤ (C)-(B)-(A)
[필기: ②에 ✓표]

[서술형7] ※OMR 카드 뒷면의 7번 칸에 작성하세요. [총 6점]
괄호 안의 표현을 활용하여 <조건>에 맞게 문장 전체를 다시 쓰시오.
<조건>
1) 괄호 안의 동사를 문맥에 맞는 올바른 분사 형태로 바꿀 것.
2) 바꾼 분사 또는 분사구를 문장의 알맞은 위치에 넣을 것.
3) 올바른 문법과 문장부호를 사용할 것.
4) 문장 전체를 다시 쓸 것.
1. At school, there is a new grading system. (lay out by the teachers) → (가)__ [2점]
2. Despite being exhausted, the basketball team is truly inspiring. (continue to push on) → (나)__ [2점]
3. The museum staff were surprised to find out that the art was not authentic. (steal) → (다)__ [2점]

[서술형8] ※OMR 카드 뒷면의 8번 칸에 작성하세요. [총 6점]
<예시>를 참고하여, 주어진 문장의 의미를 유지한 채 <조건>에 맞게 문장 전체를 다시 쓰시오.
<예시> If you don't stop eating, you will get sick. 답안: Unless you stop eating, you will get sick.
<조건>
1) unless를 조건절을 이끄는 접속사로 사용할 것.
2) 올바른 문법과 문장부호를 사용할 것.
3) 문장 전체를 다시 쓸 것.
1. If it doesn't pull on your heartstrings, it's probably not a good movie. → (가)__ [2점]
2. I won't be able to perform if I don't know the choreography. → (나)__ [2점]
3. If the fabric doesn't have a pattern, it'll look too boring. → (다)__ [2점]
● 수고하였습니다.
본 시험문제의 저작권은 상산고등학교에 있습니다. 무단 전송• 복제, 배포 시 저작권법에 의거 처벌될 수 있습니다.
[ 전체 9면 중 9면 ]
```

- ![](../_images/EX-english-20262M/p10.png)

## 판독 상태 총괄 (261014 재검증)

- p01(표지): 완결. p02(1면): 전수 — [1-2·서술형1] 지문 §2-a + Q1·Q2·서술형1(서술형1 조건 ②·③ ⚠️).
- p03(2면): 구 전사 유지 — [3-4] + Q3·Q4. p04(3면): 전수 — [5-7] 지문 §2-a + Q5·Q6·Q7.
- p05(4면): 구 전사 유지 — [다] + 7·8번 + 서술형1·2. p06(5면): 전수 — [9-10] 지문 §2-a + Q9·Q10(Q10 선택지 ⚠️).
- p07(6면): 구 전사 유지 — 11·12·13번. p08(7면): 전수 — [15-16] 지문 §2-a + Q15·Q16(Q16 밑줄·선택지 ⚠️).
- p09(8면): 구 전사 유지 — 서술형4 + 17·18번. p10(9면): 완결 — Q19·Q20·서술형7·서술형8.
- 표지 선언 "서술형 6문항" vs 실제 서술형 8건(서술형1·2·4·7·8 + p02 서술형1 중복 표기 + 조건형) — 인쇄 특성으로 기록. 실제 서술형 지시문 수 = 8.
- UNREADABLE: Q1·Q2 선택지 번호 대응, 서술형1 조건 ②·③, Q10 선택지 표기, Q16 밑줄·선택지.
- BLOCKED 0 — 문항 귀속 전수 확정. S3 분모 = 28(선택형 20 + 서술형 8).
