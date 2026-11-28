---
author: 메인 루프 (Codex/OMX = gpt-6-astra)
responsibility: type-extractor intake integrity audit
instruction: .claude/agents/type-extractor.md
grade: proposal
model_mode: astra-only
unit: EX-english-20261M
date: 2026-10-07
verdict: PASS
---

# 2026-1M 영어 정합성 감사

기존 정제물에 대한 메인 루프 직접 감사이며 독립 유형 검토가 아니다. 정제·전사·meta 수정은 하지 않았다.

## A. 완비
- 원본 `origin_data/EX-english-20261M/1학년1학기_공통영어1_중간.pdf`: `len(fitz.open(path))=10`.
- `corpus/_images/EX-english-20261M/p*.png` 10장, `native/p*.png` 10장. native p01~p10 직접 열람, 표지+인쇄1~9면의 연속성과 마지막 종료 문구 확인.
- meta 필수6필드 결측=[]; render_dpi=160; transcribe 행10개. meta pages=9는 주석이 명시한 인쇄 본문쪽수다. 물리10=표지1+본문9이며 누락이 아니다. 현재 A기준인 원본 물리쪽수=이미지수에 대해 통과. 기존 dpi 필드의 두 정의에 관한 결정 요청을 이 감사로 해소하거나 수정하지 않는다.

## B. ID·배점
표지에서 선택22·서술6 확인; 이미지 전수 번호 확인 후 원문 머리 `###`를 파싱했다. 전사의 23~28은 편집상 연속 번호이며 인쇄 식별자 `[서술형1]`~`[서술형6]`를 사용했다.
expected=28, observed=28, duplicate=[], missing=[], extra=[], meta.items=28.
선택60.0+서술40.0=100.0. 전체 expected/observed/배점 목록은 `261007_EX-english-20261M_intake_evidence.json`에 저장.

## C. 유형 정보 보존 대조
| 실제 판독 이미지 | 원문 식별자 | 대조 결과 |
|---|---|---|
| native/p02.png | 선택1,2,3 | 발문·선지·That 밑줄·배점 일치 |
| native/p03.png | 선택4,5 | 문두 빈칸·부정 발문·양단 연속지문 보존 |
| native/p04.png | 선택6,7; 서술1 | 공유지문[7,서술1], 요약2칸, tendency/5형식/vulnerable 조건 보존 |
| native/p05.png | 선택8,9,10 | 삽입 박스·①~⑤ 위치·선지 보존 |
| native/p06.png | 선택11,12,13; 서술2 | 앞뒤 고정박스+3단락, [12-13] 공유, 밑줄(a)~(e), 요약 제시어·추가허용 조건 보존 |
| native/p07.png | 선택14,15; 서술3 | P-지문 이미지 링크·공유관계·반복(가)·비교급/세 단어 이상/제시어/동사 추가 조건 보존 |
| native/p08.png | 선택16,17,18 | [16-17] 공유, 밑줄 대상, 순서3단락·선지 보존 |
| native/p09.png | 선택19,20; 서술4 | [19,서술4] 공유, ⓐ, 4개 제시표현, 순서3단락·선지 보존 |
| native/p10.png | 선택21,22; 서술5,6 | 어법 밑줄·삽입 위치, of+-ing/while·whereas/전체문장 조건·부분배점 보존 |

P-지문 전문을 신규 전사하지 않았다. 이미지 자체를 대조했다. 서술2의 `to to`와 서술3의 반복(가)는 원문 관측이며 고치거나 오탈 판정하지 않는다. 필기는 정답 근거로 사용하지 않는다. 문항별 유형 정보 결손 BLOCKED=[]; 별도 수정 요청0.

## D. 누출·예외
`re.search(r'\b(?:T|W)-\d\d|Tier\s*[123]', line)` 전사본 결과=[].
`변형\s*축|함정` 검색의 L11,L643은 '분류 판단 없음' 금지 설명뿐이다. 전 문항의 구조 기록도 읽었으며 실제 유형 배정·함정 판단 누출은0.
P-지문 링크와 구조 사실이 p07 이후에 있고, 이전 전문은 예외 신설 전 작성본임이 L271~274에 명시되어 있다. 기존 전문을 다시 작성하지 않았다.

## 실행 증거·판정
2026-10-07 PowerShell UTF-8 환경에서 `python -X utf8 -`로 pathlib/fitz/yaml/csv/re를 사용해 물리쪽수·파일수·필수필드·transcribe행·문항 머리·배점을 검사했다. 첫 실행은 인코딩 별칭 `utf8-sig` 오류(exit1); `utf-8-sig`로 고친 동일 검사 재실행 exit0, warnings=[]. 원본이나 판정 기준 변경 없음.
기계 검사 전체 출력은 위 JSON, C축은 `view_image` native p01~p10 직접 대조 증거다. **PASS — 유형 제안 진입 가능**, 정본 반영 승인이나 독립 감사 통과를 뜻하지 않는다.
