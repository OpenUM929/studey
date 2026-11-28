# EX-english-20251F 분석 레코드: 시작 줄 transcript(공유 머리 포함; 7·8번 공유 지문 L120–124는 번호 표지가 없어 6번 범위를 L119에서 끊고 given에 명시),
# 배점 지면 인쇄값(선택 70 + 서답 30), 정답 공식 키(2025-1F 정답 PDF p1 공통영어 열 — 25·26번은 국어 열과 짝, 배점 합 70.0; p2 서3), 서1·2·4·5는 키 미공개 → 작성자 모범답.
# 면 배치: 「*뒷면에도 문제가 있습니다」 표지(5·6·11·13·20·25·26 뒤) + 축소 이미지. 분석 수기(Opus).
import json
from pathlib import Path
u = 'EX-english-20251F'
START = {'선택1': 41, '선택2': 50, '선택3': 57, '서답1': 67, '선택4': 77, '선택5': 86, '서답2': 103, '선택6': 112, '선택7': 125, '선택8': 131, '선택9': 137,
         '선택10': 140, '선택11': 143, '선택12': 148, '선택13': 156, '선택14': 164, '선택15': 172, '선택16': 180, '선택17': 188, '선택18': 196, '선택19': 201,
         '선택20': 203, '선택21': 211, '선택22': 217, '선택23': 223, '선택24': 232, '선택25': 245, '선택26': 260, '서답3': 273, '서답4': 283, '서답5': 292}
END_OVERRIDE = {'선택6': 119}
END_ALL = 301
SC = [2.6, 2.8, 2.5, 2.6, 3, 2.2, 2.6, 2.6, 2.5, 2.4, 3, 2.1, 2.2, 2.3, 2.5, 2.3, 3, 3.6, 2.6, 2.8, 3, 2.9, 3.1, 2.3, 3, 3.5]
KEY = '③⑤⑤②①②④⑤②③⑤②②③④①④①②⑤④③①②①④'
SEO = {'서답1': (8, '(가) some inner sense which had been with him since birth (나) his preferences of the language were influenced by emotional associations (작성자 모범답)'),
       '서답2': (6, '(가) analyzing a video to see who was depicted (나) machines are fooled by such simple devices (작성자 모범답)'),
       '서답3': (10, 'managed to / access / relieved / companion / checked on (공식 키)'),
       '서답4': (3, 'To my surprise, it rode on my hand all the way to the top. (작성자 모범답)'),
       '서답5': (3, 'To my amazement, a little arm started to grow back. (작성자 모범답)')}
PG = {}
for pg, ks in {'p02': [1, 2], 'p03': [3, '서답1'], 'p04': [4, 5], 'p05': ['서답2', 6], 'p06': [7, 8], 'p07': [9, 10, 11], 'p08': [12, 13],
               'p09': [14, 15, 16, 17], 'p10': [18, 19, 20], 'p11': [21, 22, 23], 'p12': [24, 25], 'p13': [26], 'p14': ['서답3', '서답4', '서답5']}.items():
    for kk in ks: PG[kk if isinstance(kk, str) else '선택%d' % kk] = pg
A = {
 '선택1': ('T-02', '조지프 콘래드 생애 3단락', '불일치(긴 환언 선지)', '학업에 힘을 쏟지 않음 → 「라틴어·독일어에 큰 관심」 ③', '추방·결핵·자살 시도 순서(①②④)'),
 '선택2': ('T-03', '콘래드와 다언어 — 밑줄 ⓐ「다언어 사용자는 삶의 측면마다 언어를 연결」', '밑줄 개념에 해당하지 않는 사례', '프랑스어 표현이 세련돼 보인다는 믿음은 삶의 측면-언어 연결이 아님 ⑤', '감정·기억 연결 사례(①~④) 구분'),
 '선택3': ('T-03', '[3-서1] 콘래드의 영어 문학 성공 + 밑줄 ⓐ~ⓔ', '밑줄 다섯 곳의 의미 중 부적절', 'ⓔ 비평가들은 지금 아무도 기억 못함 → 「정체를 숨겼다」 ⑤', '밑줄 여러 곳 한 문항 판정'),
 '서답1': ('W-01', '콘래드 요약문 빈칸 (가)(나) + <조건>', '(가) 관계대명사 필수 + 제시어 (나) 수동태 필수 + 제시어 영작', '(가) some inner sense which had been with him since birth (나) his preferences of the language were influenced by emotional associations (작성자 모범답)', '관계대명사 외 단어 추가 금지 위반'),
 '선택4': ('T-02', '[4-5] [A] 경기장 얼굴 인식 감시 찬반', '불일치', '촬영 대상은 촬영 사실을 통보받지 못함 → 「보안 요원에게 알렸다」 ②', '신뢰성 미입증(③) 참 판단'),
 '선택5': ('T-12', '[4-5] [A]+[B] 얼굴 인식 편향 연구', '두 지문 관계 정리문 빈칸 (가)(나)', '[B]는 반대론자의 「신뢰할 수 없다」 주장을 뒷받침 → opponents / be unreliable ①', 'privacy(③) — [B]의 근거는 오류율'),
 '서답2': ('W-03', '생체 인식 시스템 글 빈칸 (가)(나) + 우리말 해석·제시어 조건', '해석에 맞춘 제시어 영작(문법 지시 없음)', '(가) analyzing a video to see who was depicted (나) machines are fooled by such simple devices (작성자 모범답)', '수동(be fooled by) 누락'),
 '선택6': ('T-01', '로마·바이킹과 기후 변화', '주제', '기후 변화가 문명의 성쇠에 영향 ②', '추위만(①)·건조만(④) 부분'),
 '선택7': ('T-02', '[7-8 공유 지문 L120–124] 날씨와 기후의 구분', '불일치', '기상학자는 허리케인 경로 예측 전 버뮤다 고기압 세기를 확인 → 주객 전도 ④', '③ 버뮤다 고기압 효과 참'),
 '선택8': ('T-03', '같은 지문 밑줄 「Climate change is clearly visible only in hindsight …」', '밑줄 함축', '변화가 일어난 뒤에야 전모 파악 → 예측 어려움 ⑤', '과거에만 일어남(①) 오독'),
 '선택9': ('T-05', '잠수 반사', '밑줄 낱말 부적절', '얼굴만 물에 담가도 반사가 「작동」 → silent ②', '④ slowed down'),
 '선택10': ('T-05', '드웩의 성장 마인드셋', '밑줄 낱말 부적절', '노력 칭찬 → 「더 도전적인」 일 → less challenging ③', '① underperform'),
 '선택11': ('T-05', '매튜 효과와 재능', '밑줄 낱말 부적절', '초기 성공이 눈덩이처럼 → 거장과의 격차를 「좁힘」 → widen ⑤', '③ innate'),
 '선택12': ('T-01', '곤충 신체 구조', '제목', '인간과 완전히 다른 기능 → ②', '생존 전략 다양화(⑤)'),
 '선택13': ('T-01', '청소년 감정 사회화와 부모', '필자 주장', '간접 지원이 적합 → ②', '직접 조언(⑤) 반대'),
 '선택14': ('T-06', '철학의 규정적 정의', '빈칸(to부정사구)', '기존 어휘로 구분 불가 → 특별한 용어 창안 ③', 'ordinary uses(②)'),
 '선택15': ('T-06', '공동체의 공(功)과 킹 목사', '빈칸(그의 역할)', '밭을 준비하는 공동체 → 남이 번성할 환경 조성 ④', '개인 재능(③) 반대'),
 '선택16': ('T-06', '부정적 경험 끼우기와 적응', '빈칸(동사구)', '적응을 끊음 → 적응 지연 ①', 'accelerate adaptation(⑤) 반대'),
 '선택17': ('T-06', '음식 맥락과 맛 지각', '빈칸(주어 명사구)', '그릇·환경이 지각을 바꿈 → 섭취 맥락 ④', '모양(①) 부분'),
 '선택18': ('T-06', '심리학 응용과 일반 지식', '빈칸(명사 한 단어)', '일반 지식의 개별 현상 적용 가능성 → relevance ①', 'particularity(③)'),
 '선택19': ('T-04', '경험과 주의 — 뉴기니 원주민', '어법 오류', '분사 수식 an adventure wandered → wandering ②', '⑤ has(주어 Diamond 단수)'),
 '선택20': ('T-03', '진실 편향 — 밑줄 ⓐ truth bias', '밑줄 개념에 해당하지 않는 사례', '의사 증거를 믿지 않음은 진실 편향의 반대 ⑤', '신뢰 사례(①~④)'),
 '선택21': ('T-08', '1995 시카고 폭염과 동네 구조 + 삽입문 「In contrast, North Lawndale …」', '문장 삽입', 'Little Village 긍정 특성(③ 뒤) 다음 대조 → ④', '① 뒤 In contrast 중복'),
 '선택22': ('T-08', '공감 — 특성 vs 상태 + 삽입문 「However, … a state characterization is more apt」', '문장 삽입', '특성 해석이 적절한 경우(② 뒤) 다음 However → ③', '④ 위치'),
 '선택23': ('T-07', '지구 기후 변화 역사', '순서 배열', 'A(80만 년 주기) → C(궤도 변화·현 온난화는 인간) → B(인간 활동 부인 불가) → ①', '(C) these climate changes 지시'),
 '선택24': ('T-10', '과학 데이터 공개', '요약 (A)(B)', 'share / depends on → ②', 'publish/is unaffected by(⑤)'),
 '선택25': ('T-10', '신용카드와 지출 고통', '요약 (A)(B)', 'higher / diminished → ①', 'fostered(③) 반대'),
 '선택26': ('T-12', '[A] 직관과 전문성 착각 + [B] 홍역과 비전문가의 정보', '추론으로 가장 먼 것', '[A]에 따르면 사람은 자기와 비슷한 사람을 개방적이라 여김 → 케네디가 반대 입장 의사를 더 개방적이라 여긴다는 ④ 거짓', '[A] 「expert」 사례 대응(③) 참'),
 '서답3': ('W-02', '<보기> 어휘 10개 + 5문장 빈칸', '어휘 선택 + 어형 변화', 'managed to / access / relieved / companion / checked on (공식 키)', '시제(manage → managed)·형용사(relieved)'),
 '서답4': ('W-01', '「My Octopus Teacher」 발췌 밑줄 「I was surprised that …」', '[to one\'s + 감정 명사] 구문으로 밑줄 문장 전체 재작성', 'To my surprise, it rode on my hand all the way to the top. (작성자 모범답)', 'To my surprising(형태 오류)'),
 '서답5': ('W-01', '같은 작품 발췌 밑줄 「I was amazed that …」', '[to one\'s + 감정 명사] 구문 재작성', 'To my amazement, a little arm started to grow back. (작성자 모범답)', '감정 명사형(amazement) 오류'),
}
keys = list(START)
rows = []
for j, kk in enumerate(keys):
    s = START[kk]
    e = END_OVERRIDE.get(kk, START[keys[j + 1]] - 1 if j + 1 < len(keys) else END_ALL)
    t, g, a, so, tr = A[kk]
    if kk.startswith('선택'):
        n = int(kk[2:]); sc, ans = SC[n - 1], KEY[n - 1]
    else:
        sc, ans = SEO[kk][0], SEO[kk][1].rsplit(' (', 1)[0]
    rows.append(dict(id=kk, score=sc, lines=[s, e], page=PG[kk] + '.png', type=t, given=g, action=a, solution=so, trap=tr, answer=ans))
assert len(rows) == 31 and len(KEY) == 26
Path('output/261011/261011_english_20251F_assignments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf8')
print(len(rows), round(sum(r['score'] for r in rows), 2))
