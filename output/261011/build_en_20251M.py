# EX-english-20251M 분석 레코드: 시작 줄 transcript(공유 머리 포함), 배점 지면 인쇄값(선택 70 + 서답 30), 정답 공식 키(2025-1M 정답 PDF p1 공통영어 열; p2 서3),
# 서1·2·4·5는 키 미공개 → 작성자 모범답. 분석 수기(Opus). 현행 공통영어1 첫 중간.
import json
from pathlib import Path
u = 'EX-english-20251M'
START = {'선택1': 42, '선택2': 56, '선택3': 62, '서답1': 73, '선택4': 83, '선택5': 92, '선택6': 99, '선택7': 106, '선택8': 119, '선택9': 124, '서답2': 130,
         '선택10': 145, '선택11': 166, '선택12': 181, '선택13': 188, '선택14': 195, '선택15': 202, '선택16': 210, '선택17': 212, '선택18': 214, '선택19': 226,
         '선택20': 231, '선택21': 237, '선택22': 244, '선택23': 251, '서답3': 253, '서답4': 263, '서답5': 272}
END_ALL = 281
SC = [3, 2.2, 3.3, 3.5, 2.6, 2.5, 2.4, 2.5, 3, 3.3, 3.5, 3.4, 2.9, 2.7, 3.1, 3.2, 3.2, 3.4, 3.1, 3.3, 3.6, 3.2, 3.1]
KEY = '②⑤⑤③⑤③①③②③②①④③①⑤⑤②⑤④③③⑤'
SEO = {'서답1': (5, 'The groups who have the center table outdoors have far more positive views toward a school than those who see themselves as losers. (작성자 모범답)'),
       '서답2': (5, '(가) the long-term effects of false information (나) the editors should have double-checked their facts (작성자 모범답)'),
       '서답3': (10, 'speak up / divisive / stick to / consequence / anxious (공식 키)'),
       '서답4': (5, 'I could not speak up because I was afraid of being ridiculed or being wrong. (작성자 모범답)'),
       '서답5': (5, 'It is called "the Hawaiian" because that was what was written on the pineapple can. (작성자 모범답)')}
PG = {}
for pg, ks in {'p02': [1, 2], 'p03': [3, '서답1'], 'p04': [4, 5, 6], 'p05': [7, 8, 9], 'p06': ['서답2', 10], 'p07': [11, 12], 'p08': [13, 14, 15],
               'p09': [16, 17, 18, 19], 'p10': [20, 21, 22, 23], 'p11': ['서답3', '서답4', '서답5']}.items():
    for kk in ks: PG[kk if isinstance(kk, str) else '선택%d' % kk] = pg
A = {
 '선택1': ('T-02', '[1-2] 미네소타 기아 실험 4단락 + 「About the Experiment」 정리표 ①~⑤', '표 정리 내용 불일치', '참가자는 브로셔에 응한 자원자 → 「강제 참여」 ②', '단계별 칼로리·증상 세부(④) 의심'),
 '선택2': ('T-03', '[1-2] 밑줄 「the answer was far more complex than simply, "Give them food."」', '밑줄 함축', '재활기 우울·혼란 지속 → 심리적 지원도 필요 ⑤', '식량 생산 수단(④) 연상'),
 '선택3': ('T-03', '[3-서1] (A) 고교 점심 지형 + 밑줄 ⓐ~ⓔ', '밑줄 다섯 곳의 의미 중 부적절', 'ⓔ는 「외모·태도가 다른 학생이 연극반을 더 관대하다고 느낌」 — 주체를 연극반으로 뒤바꾼 ⑤', '밑줄 여러 곳을 한 문항에서 판정 — 시점(누가 느끼나) 교체'),
 '서답1': ('W-03', '(A)+(B) 종합 + <조건> 제시어(비교급 구 재료)·(나)는 (A)에서 찾아 추가', '제시어 재구성 영작 + 찾아 쓰기', 'The groups who have the center table outdoors have far more positive views toward a school than those who see themselves as losers. (작성자 모범답)', '비교 대상(than 이하) 순서 뒤집음'),
 '선택4': ('T-02', 'Chaparral 고교 — 교외 학교 폭력·중퇴율·학교 중심성', '추론 일치', '부적응 학생이 더 이상 떠나지 않음 → 다양한 요구에 대응해야 ③', '다양성(①)·도심 폭력 통념(②) 반대'),
 '선택5': ('T-01', '문제 학생과 소외 경험', '주제', '경제보다 가족·이전 사회 경험 → 주변화 경험이 학교 위기에 반영 ⑤', '경제 요인(④) 반대'),
 '선택6': ('T-01', '팩트체커의 업무', '제목', '정확성 유지 → ③', '경험 부족(②) 세부'),
 '선택7': ('T-10', 'Vorick 가족 — 오보 피해', '요약 (A)(B)', 'harassment / prior to → ①', 'after(②) 시점 반전'),
 '선택8': ('T-05', '[8-9] 신문·잡지의 팩트체킹 + 밑줄 ⓐ~ⓔ', '밑줄 낱말 부적절', '뉴요커는 팩트체킹 우수로 유명 → dubious(의심스러운) ③', '② rigid 시간 제약'),
 '선택9': ('T-02', '[8-9] 같은 지문', '불일치', '70~80년대 기준 하락 후 브라운이 재건 → 「안정적으로 유지」 ②', '루머 사례(③) 참 판단'),
 '서답2': ('W-03', '(A) 초기 팩트체킹 + (B) 가상 인터뷰 빈칸 (가)(나)', '제시어 전부 + 단어 수(6·7) 조건 영작', '(가) the long-term effects of false information (나) the editors should have double-checked their facts (작성자 모범답)', '(나)를 6단어(should double-check)로 써서 단어 수 위반'),
 '선택10': ('T-03', '숫자로 바꾼 삶 — 밑줄 「turning people\'s lives into numbers is morally insulating」', '밑줄 의미에 해당하는 사례와 근거', '수치가 개인의 고통을 담지 못함 → 지진 사망자 2,000명 ③', '통계 왜곡(②④⑤) 사례 — 「도덕적 차단」이 아닌 「수치 착시」'),
 '선택11': ('T-12', '[11-12] (A) 피아제 — 도덕성 자기 구성 + (B) 피아제 — 조작·또래 토론', '두 지문 불일치', '(B)는 또래와 함께 관찰·행동으로도 지식 획득 → 「남을 보지 말고 혼자」 ②', '양쪽 공통 진술(④⑤) 참 판단'),
 '선택12': ('T-06', '[11-12] (B)의 빈칸', '빈칸(또래 토론의 역할)', '인지 갈등 유발 → 인지 발달 기회 제공 ①', '성인 직접 학습(②) 반대'),
 '선택13': ('T-01', '주인공과 관객의 관계', '제목', '관객이 동일시할 수 있게 → ④', '적·친구 경계 지우기(⑤) 반대'),
 '선택14': ('T-06', '과학의 다양성과 객관성', '빈칸(조건절)', '다양한 집단이 연구할 때 신뢰 → ③', '통일된 집단(②) 반대'),
 '선택15': ('T-06', '자율주행 비유와 의료 기술', '빈칸(현재 단계)', '개인 맞춤 진료 가능 → 환자를 개별자로 이해 ①', '자율주행 문장(②)을 그대로'),
 '선택16': ('T-05', '과학의 문화적 성격', '밑줄 낱말 부적절', '순수 객관 세계는 「발견」되는 것 → created ⑤', '④ uninfluenced'),
 '선택17': ('T-05', '소비와 투자', '밑줄 낱말 부적절', '교육 투자 우선 → 경제 성장 「증진」 → reduced ⑤', '② richer'),
 '선택18': ('T-07', '청년 이주의 영향', '순서 배열', 'B(가계 차원) → A(This means 부모 부양) → C(In addition 공동체 차원) → ②', '(C) In addition 위치'),
 '선택19': ('T-08', '플라톤의 사랑과 아름다움의 형상 + 삽입문(삼각형)', '문장 삽입', '삼각형의 추상 관념 뒤 → ⑤', '④ 숫자 5 예시 뒤'),
 '선택20': ('T-08', '알고리즘과 꿀벌 춤 + 삽입문 「Instead, they evaluate …」', '문장 삽입', 'just tell other bees가 아님(However) → Instead → ④', '③ 위치'),
 '선택21': ('T-08', '감정의 분자적 이해 + 삽입문 「But it does remind us …」', '문장 삽입', '영향은 줄지 않음 → But 통제 능력 상기 → ③', '② 위치'),
 '선택22': ('T-03', '공감의 스포트라이트 — 밑줄 「empathy really is a spotlight」', '밑줄 함축', '특정 사례에 집중 → 다수의 고통에 눈멂 ③', '공정한 대우(①) 반대'),
 '선택23': ('T-04', '자기 돌봄', '어법 오류', '관계사 the one of whom can change → who ⑤', '② make yourself helpful(목적격 보어 형용사)'),
 '서답3': ('W-02', '<보기> 어휘 12개 + 5문장 빈칸', '어휘 선택 빈칸', 'speak up / divisive / stick to / consequence / anxious (공식 키)', '형용사·명사 품사 혼동'),
 '서답4': ('W-03', '밑줄 「A little black hole inside of me swallowed my voice」', '의미를 영어 완전한 문장으로', 'I could not speak up because I was afraid of being ridiculed or being wrong. (작성자 모범답)', '비유를 그대로 옮김'),
 '서답5': ('W-03', 'Hawaiian 피자 유래', '이유를 영어 완전한 문장으로', 'It is called "the Hawaiian" because that was what was written on the pineapple can. (작성자 모범답)', '하와이 재료 때문이라고 오답'),
}
keys = list(START)
rows = []
for j, kk in enumerate(keys):
    s = START[kk]
    e = START[keys[j + 1]] - 1 if j + 1 < len(keys) else END_ALL
    t, g, a, so, tr = A[kk]
    if kk.startswith('선택'):
        n = int(kk[2:]); sc, ans = SC[n - 1], KEY[n - 1]
    else:
        sc, ans = SEO[kk][0], SEO[kk][1].rsplit(' (', 1)[0]
    rows.append(dict(id=kk, score=sc, lines=[s, e], page=PG[kk] + '.png', type=t, given=g, action=a, solution=so, trap=tr, answer=ans))
assert len(rows) == 28 and len(KEY) == 23
Path('output/261011/261011_english_20251M_assignments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf8')
print(len(rows), round(sum(r['score'] for r in rows), 2))
