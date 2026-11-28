# EX-english-20252F 분석 레코드: 줄 범위·배점은 transcript에서 기계 산출, 분석 필드는 수기(Opus).
import json, re
from pathlib import Path
u = 'EX-english-20252F'
L = (Path('corpus') / u / 'transcript.md').read_text(encoding='utf8').splitlines()
st, sc = [], {}
for i, l in enumerate(L, 1):
    m = re.match(r'(\d+)\. .*\[ ?(\d+(?:\.\d+)?) ?점 ?\]', l) or re.match(r'(\d+)\. .*\[ (\d+(?:\.\d+)?)점 \]', l)
    if m and int(m[1]) <= 28 and not st or (m and int(m[1]) == len([x for x in st if x[0].startswith('선택')]) + 1):
        st.append(('선택' + m[1], i)); sc['선택' + m[1]] = float(m[2])
    m2 = re.match(r'\[ 서답형(\d)\((서술|단답)\) \].*\[ ?총?(\d+) ?점', l)
    if m2:
        st.append(('서답' + m2[1], i)); sc['서답' + m2[1]] = float(m2[3])
end = next(i for i, l in enumerate(L, 1) if l.startswith('● 수고하였습니다'))
rng = {k: (s, (st[j + 1][1] - 1) if j + 1 < len(st) else end) for j, (k, s) in enumerate(st)}
pg = {}
for p, ns in {'p02': [1, 2], 'p03': [3, 4], 'p04': [5, 6], 'p05': [7, 8], 'p06': [9, 10, 11], 'p07': [12, 13, 14], 'p08': [15, 16], 'p09': [17, 18, 19], 'p10': [20, 21, 22, 23], 'p11': [24, 25], 'p12': [26, 27, 28]}.items():
    for n in ns: pg['선택%d' % n] = p
pg.update({'서답1': 'p02', '서답2': 'p13', '서답3': 'p14', '서답4': 'p14', '서답5': 'p14'})
KEY = '③④④④③①②③⑤⑤②①②⑤③②①③②③②①⑤③④①④⑤'
A = {
 '선택1': ('T-01', '대륙 이동설 제안·증거 3단락(1-2·서답1 공유)', '제목', '제안(Wegener·Du Toit)+지지 증거 → ③', '논쟁(②)·철학적 기원(④) 지엽'),
 '선택2': ('T-02', '같은 지문, ⓐ 지시 선택지', '불일치', 'Ortelius가 3세기 전 먼저 알아챔 ↔ ④ "the only one" → ④', '"meteorologist"를 geologist 아님으로 환언한 ①을 오류로 봄'),
 '서답1': ('W-01', 'ⓑ(Glossopteris 화석) 설명 빈칸 (가)(나)', '(가) 마지막 문단 연속 4단어 (나) 조동사 must 포함 영작', '(가) were once joined together (나) must have been located closer — 작성자 풀이(공식 키 미공개)', '(나) must+have p.p. 과거 추측 대신 must be, (가) 단어 수'),
 '선택3': ('T-02', '[A] 판구조론이 대륙 이동설을 지원', '[A] 불일치', 'plate tectonics "came to the aid of" ↔ ④ opposing → ④', 'ⓐ 관용구 took things too far 환언(①)'),
 '선택4': ('T-12', '[A] Wegener / [B] Chladni·Biot 운석', '[A]를 바탕으로 [B] 이해 불일치', 'Biot 보고는 Chladni를 지지 ↔ ④ disproving → ④', '두 지문 대응(새 증거=Biot)은 맞고 결과만 역전'),
 '선택5': ('T-02', '영어사 OE·ME·ModE', '불일치', 'beef 등은 프랑스어 = 먹는 쪽(정복자), 돌보는 쪽은 영어 화자 ↔ ③ → ③', '"French for the table, English for the stable" 역할 귀속'),
 '선택6': ('T-12', '[A] 규범/기술 문법 정의 + [B] 언어학자 발화(삽화)', '[A]로 [B]의 빈칸 (가)(나) 추론', '실제 사용 기술 → (가) imposing rules (나) descriptive → ①', '(가)에 describing patterns(②) — rather than 대조 놓침'),
 '선택7': ('T-01', 'SE·변이·사전 등재·문법 변화(7-8 공유)', '제목', '지역·시대에 따른 변이 → ②', '규범주의 성과(④) 역방향'),
 '선택8': ('T-03', '밑줄 「변하지 않는 언어는 쓰이지 않는 언어뿐」', '밑줄 명제의 사례로 가장 거리가 먼 것', '변화=살아 있음 → ③ 고대 그리스어가 변하지 않으면서 활발히 쓰인다(명제 반례, 사실도 아님) → ③', '모든 선택지가 언어 변화 소재 — 명제와의 방향(지지/반례)을 따짐'),
 '선택9': ('T-02', '영어 killer 논쟁·라틴어 분화·양층언어', '불일치', '표준 문어=구심력, 구어 변종=원심력 역할 역전 → ⑤', 'centrifugal/centripetal 용어 교차'),
 '선택10': ('T-07', '언어 소멸·탄생 (A)~(D)', '(A) 다음 순서', '(A) 활동가 해법 → (D) First…원인 → (C) And while…수치 의심 → (B) 탄생 과소평가·르네상스 → ⑤', '(B) "those changes" 지시 대상'),
 '선택11': ('T-05', '같은 지문 (a)~(e)', '어휘 부적절', '죽음이 탄생 대비 과대평가 → (b) underestimated → overestimated → ②', '(B)가 순서상 마지막이라 맥락을 늦게 잡음'),
 '선택12': ('T-10', '웨일스어 등 소생 노력 평가', '요약 (A)(B)', '실망스러워 보임 + 진화로서의 변형 → fruitless·adaptation → ①', '(B) diversity(⑤)와 (A) 반대'),
 '선택13': ('T-01', '격변설→동일과정설', '제목', '설명 방식의 전환 → ②', '방향 역전 ④(점진→급변)'),
 '선택14': ('T-09', '이주=문제라는 통념 반박', '무관 문장', '이주의 긍정 효과 흐름 속 ⑤ 선택성이 사회 문제 원인 → ⑤', '④ 선택성 사실 진술은 흐름 내'),
 '선택15': ('T-06', '유가 하락의 이익', '빈칸(Conversely 대조 진술)', '공급 축소에 따른 유가 상승은 경제에 적신호 → ③', '②는 원인·결과 순서 역전(총공급 수축이 유가 상승을 낳는다)'),
 '선택16': ('T-06', 'Johnson·Newport 이민 연령 연구', '빈칸', '도착 연령이 빠를수록 문법 정확 → ②', '노출 기간(③) — 기간은 동일 통제'),
 '선택17': ('T-06', '보너스 도장 카드 실험', '빈칸', '목표에 더 가깝다고 믿음 → ①', '실제 동일 조건(⑤)을 답으로'),
 '선택18': ('T-06', '종이의 주름·강성', '빈칸', '주름 유지 + 단단함 조합 → ③', '찢어짐 취약성(①)은 일부 속성'),
 '선택19': ('T-02', '설탕 산업 자금 연구', '불일치', '연구가 설탕에서 관심을 돌림 ↔ ② focusing on sugar → ②', '"leading the nation away from" 부정 방향'),
 '선택20': ('T-05', '정신건강 낙인', '어휘 부적절', '낙인 해체 = 부정적 태도 제거 → ③ preserving → ③', '해체(deconstruct)의 방향'),
 '선택21': ('T-05', '역량 접근법과 동물', '어휘 부적절', '인간 형태가 기준이 아님 → ② matters → doesn\'t matter → ②', '앞 "does not rank animals by similarity"와의 일관성'),
 '선택22': ('T-04', '물리 상수의 정밀성', '어법 오류', 'means 뒤 명사절 접속사 that → ① what 오류 → ①', '② 전치사+관계대명사, ③ 가정법 과거완료'),
 '선택23': ('T-03', '금본위 화폐', '밑줄 this purpose 지시 의미', '정부의 통화 팽창 제한 → ⑤', '② 금 가치 이전 — 본문이 오해라고 한 해석'),
 '선택24': ('T-03', '전통 식단과 영양 실험', '밑줄 함축', '모르는 게 많으니 전통 음식 우선 → ③', '채식(①)·균형(④) 일반론'),
 '선택25': ('T-03', '고통의 사적 성격과 정치', '밑줄(인용) 함축', '자기 고통은 확실, 타인의 고통은 의심 → ④', '공감 본능(②) 반대 방향'),
 '선택26': ('T-10', 'HR/LR 쥐 도파민 수용체', '요약 (A)(B)', '수용체 부족 → 중독 후 상승 → insufficient·elevated → ①', 'reduced·diminished(③) — (B) 방향 역전'),
 '선택27': ('T-07', '자기 복잡성', '순서', 'Some(복잡) → (C) Others(덜 복잡)+부정 사건 → (A) 낮을 때 → (B) In contrast 높을 때 → ④', '(B) In contrast의 대조 대상'),
 '선택28': ('T-08', '문자와 사제 권력', '문장 삽입', 'these leaders = 사제들(④ 뒤 문장) → 그다음 ⑤ → ⑤', '④ 자리(사제 언급 전)에 넣으면 these leaders 지시 불가'),
 '서답2': ('W-03', '[A] 자유주의/유교 가족관 + [B] 한국 돌봄', '[A]에서 (가) 한 단어 (나) to 포함 구 찾아 쓰기', '(가) Confucian (나) (primarily) assign welfare responsibilities to the family — 작성자 풀이', '(나) 범위(구 시작·끝), to 조건을 문법 지시로 오인'),
 '서답3': ('W-02', 'words 10개 중 선택·어형 변화', '문장 빈칸 5개', '(1) surroundings (2) exploration (3) on my own (4) brought up (5) entrepreneur — 공식 키', 'on one\'s own의 소유격 변환(my), bring up 시제'),
 '서답4': ('W-01', 'Van Gogh 노란색 글 [A] + 제시어', 'to부정사(동사+목적어+to부정사) 구조로 문장 산출', 'Van Gogh\'s medical condition forced him to see mainly yellow. — 작성자 풀이', 'force의 과거형·목적격 him 누락'),
 '서답5': ('W-01', '우주 제조 글 밑줄 문장', 'if 가정법 과거로 밑줄 문장 전체 재작성', 'If there were no effects of gravity, products that require a uniform quality would be easier to mix. — 작성자 풀이(If it were not for … 허용 가능성)', '시제 일치(과거형) 위반, 문장 일부만 작성'),
}
rows = []
for k, (s, e) in rng.items():
    t, g, a, so, tr = A[k]
    n = int(k[2:]) if k.startswith('선택') else None
    rows.append(dict(id=k, score=sc[k], lines=[s, e], page=pg[k] + '.png', type=t, given=g, action=a, solution=so, trap=tr, answer=KEY[n - 1] if n else None))
assert len(rows) == 33 and set(r['id'] for r in rows) == set(A), (len(rows), set(A) - set(r['id'] for r in rows))
Path('output/261011/261011_english_20252F_assignments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf8')
print([(r['id'], r['score']) for r in rows])
