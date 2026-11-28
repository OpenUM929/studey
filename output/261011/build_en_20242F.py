# EX-english-20242F 분석 레코드 생성: 줄 범위는 transcript에서 기계 산출, 분석 필드는 아래 수기 표(Opus 판단). 형식 변환만.
import json, re
from pathlib import Path
u = 'EX-english-20242F'
L = (Path('corpus') / u / 'transcript.md').read_text(encoding='utf8').splitlines()
starts = []
for i, l in enumerate(L, 1):
    m = re.match(r'### 선택형 (\d+)$', l) or re.match(r'### \[ 서답형 ?(\d)', l)
    if m:
        starts.append(('선택%s' % m[1] if l.startswith('### 선택') else '서답%s' % m[1], i))
end_line = next(i for i, l in enumerate(L, 1) if l.startswith('*수고하셨습니다'))
rng = {k: (s, (starts[j + 1][1] - 1) if j + 1 < len(starts) else end_line) for j, (k, s) in enumerate(starts)}
PAGE = {**{'선택%d' % n: p for p, ns in {'p02': [1, 2], 'p03': [3, 4], 'p04': [5, 6, 7], 'p05': [8, 9, 10], 'p06': [11, 12, 13, 14], 'p07': [15], 'p08': [16, 17, 18], 'p09': [19, 20], 'p10': [21, 22, 23], 'p11': [24]}.items() for n in ns},
        '서답1': 'p11', '서답2': 'p12', '서답3': 'p13', '서답4': 'p13', '서답5': 'p13'}
SCORE = [2.6, 3.1, 2.7, 2.7, 2.9, 2.5, 3.1, 3.3, 2.7, 2.5, 2.6, 2.5, 2.5, 2.7, 3.2, 3, 3.5, 3.4, 2.9, 3.3, 3.2, 3.2, 2.8, 3.1, 6, 4, 8, 6, 6]
KEY = '⑤④④②③⑤①⑤③④①③⑤③④③③④①②②②④③'
# id: (type, 주어진 것, 요구 행동, 풀이 골격, 함정, 정답(서답 비공식은 작성자 풀이 표시))
A = {
 '선택1': ('T-03', '항생제 내성균 대책 글 끝 문장 밑줄', '밑줄 문장의 함축 의미', '앞의 대책 나열 → "The alternative"=대책을 안 할 경우 → ⑤', '"alternative"를 대안적 사고로 직역(③)'),
 '선택2': ('T-02', '슈퍼버그 2단락 설명문', '불일치 선택지(환언형 긴 선택지)', '선택지별 단락 대응 → 신약 발견 "tapered off" ↔ "accelerated" → ④', '37,000명을 "hundreds of thousands"로 바꾼 ②도 오류처럼 보이나 키 ④ — 선택지 내 수치 왜곡 2개(관측: 학교 키 단일 ④)'),
 '선택3': ('T-06', '창의성·정신질환 공통 행동 연구', '빈칸(행동 특성 명사구)', '뒤 "In other words" 환언(과제 중 추가 정보 차단 불가) → ④', '정반대 ③(억제 능력), 결론부 "opening the floodgates"만 보고 ⑤'),
 '선택4': ('T-06', 'farmers/bakers 보상 실험', '빈칸(실험 결과 문장)', '희망이 예측에 영향 + "The others ... the opposite" → 한 집단의 희망=예측 → ②', '농부·제빵사 방향 역전(⑤)'),
 '선택5': ('T-06', '의인화 지각 편향 진화 설명', '빈칸(결론 문장)', 'Therefore 앞: 모호한 대상에 의도 부여 → ③', '도덕·상상 등 소재 연상 선택지'),
 '선택6': ('T-01', '맹아 미소와 사회적 피드백', '제목', '타고난 미소 + 피드백이 유지 → ⑤', '주객 전도 ①(미소가 피드백 강화)'),
 '선택7': ('T-01', '고차원계·canalization', '제목', '가능 상태가 소수로 수렴해 안정 → ①', '용어 canalization을 넣은 ③(worsen 왜곡)'),
 '선택8': ('T-03', '기후 소설 장르 소멸', '밑줄 함축', '모두가 겪으면 상상적 거리 소멸 → ⑤', '①(진부해져 가치 없음) 과잉 해석'),
 '선택9': ('T-09', '디지털 vs 언어적 은유', '무관 문장', '대조 흐름(수동 vs 능동) 속 ③ 기술이 언어 은유의 기반 — 일반론 이탈 → ③', '소재(technology·metaphor)가 같은 문장'),
 '선택10': ('T-08', '제도적 지지와 집단 간 접촉', '문장 삽입', 'however + "with" ↔ 앞 "Without institutional support" → ④', '③ 뒤 Without 문장과의 대조 단서 놓침'),
 '선택11': ('T-05', '렉틴의 해악', '(A)(B)(C) 어휘 짝', '방해/과다/치명적 → ①', '부정 문맥 반전(facilitate·immune)'),
 '선택12': ('T-05', '물 위기는 정치적', '밑줄 낱말 부적절', '"There is no need for a crisis ... but we have one" → doing little → ③', '앞의 not inevitable 이중부정 처리'),
 '선택13': ('T-04', '협력자의 사회적 이익', '어법 오류', '대동사: are perceived ... than those who do not → ⑤ are 오류', '③ 사역 had+원형, ④ 수동 were given을 오류로'),
 '선택14': ('T-04', '흡인과 기침 반사', '어법 오류', 'materials(복수) 지칭 → themselves → ③', '⑤ 분사구문 propelled'),
 '선택15': ('T-12', '[A] 사후 정보 기억 통합 이론 / [B] 목격자 사례', '[A]로 [B] 분석 중 옳지 않은 것', '④ "recollection can influence the media" 인과 역전 → ④', '두 지문 정보 교차, 인과 방향 뒤집기'),
 '선택16': ('T-03', 'Streisand effect 정의·유래', '밑줄 개념에 해당하지 않는 사례', '억압 시도→역효과 확산이 핵심 → ③ 의도된 신비 마케팅은 억압 아님 → ③', '결과(관심 증가)만 같으면 해당으로 봄 — 「의도와 반대」 조건 누락'),
 '선택17': ('T-07', 'genius 어원', '순서 배열', 'talent → (B) essence of this talent → (C) invention·Kant → (A) Hence 귀결 → ③', 'Hence의 귀결 대상'),
 '선택18': ('T-07', '발견의 가치=정보를 앞당긴 가치', '순서 배열', '(C) 가치 정의·첫 발견 → (A) Yet 곧 풀렸을 문제 → (B) latter case → ④', '"the latter case"의 지시 대상'),
 '선택19': ('T-10', '공정한 세상 믿음 실험', '요약 (A)(B)', '희생자 특성 탓 + 합리화 → ①', '(A)만 맞는 trait/combat ④'),
 '선택20': ('T-06', '곰보버섯 채집의 미적 경험', '빈칸(명사구)', '실용 목적과 즐거움의 조화 → ②', '"selfless absorption"과 혼동해 ①'),
 '선택21': ('T-06', '외생변수 통제 필요성', '빈칸(관계절)', '조작 안 하면 두 집단이 우연히 다른 변수 탓 → ②', '①(공유하는 변수) 정반대'),
 '선택22': ('T-01', '인간 가축화 가설(22-23 공유)', '제목', '두개골 변화+사회성 진화 → ②', '가축화 주체를 인간→동물로 ③④'),
 '선택23': ('T-05', '같은 지문 (a)~(e)', '어휘 부적절', '사교적일수록 짝짓기 성공 → (d) reluctant → willing/able → ④', '앞뒤 문장의 생존 논리 연결'),
 '선택24': ('T-02', '[A] 창의성-정신질환 논쟁 (서답1 공유)', '불일치', '최신 연구: 연결 약하지만 "worth pursuing" ↔ ③ discouraging → ③', '① 30명의 80%=24 수치 환산을 오류로 의심'),
 '서답1': ('W-03', '(A) 창의성-정신질환 / (B) false-cause 사례, 저자 발화 빈칸 5개', '두 글에서 찾아 쓰기(부분점수)', '(1) false-cause (2) shorter life expectancy (3) creativity/creative artists (4) don\'t fit in with societal norms and tend to think and act differently (5) arts — 작성자 풀이(공식 키 미공개)', '(4)를 일부만 옮김, (3) 대상 범주(사람/특성) 혼동'),
 '서답2': ('W-03', '슈퍼버그 원인 설명문 + 정리표', '표 빈칸 한 단어 본문 그대로', '(A) drug-resistant (B) inappropriate/unnecessary (C) complete (D) non-therapeutic — 공식 키', '형태 변형(completing), 동의어 사용'),
 '서답3': ('W-03', '청소년기 영향·정신적 경직 글 + 요약문', '(A) 제시어 재구성 (B)(C) 연속 단어 찾아 쓰기', '(A) being open to novel ideas in adolescence (B) mental rigidity (C) sense of superiority — 작성자 풀이', '(A) 단어 추가·be 형태, (C) creeping 포함 여부(3단어 연속)'),
 '서답4': ('W-02', 'Vocabulary 8개 구동사', '문장 빈칸 + 어형 변화', '(1) prevent (2) jaywalking (3) make way for — 공식 키', 'while 뒤 -ing, to 부정사 원형'),
 '서답5': ('NEW-EN-b', '시나리오 2개 + 단어 목록 8개(horse 등)', '상황에 맞는 영어 관용구 산출', '(1) You can lead a horse to water, but you can\'t make it drink. (2) Keep your friends close and your enemies closer. — 작성자 풀이', '관용구 일부만 씀, 상황 불일치 관용구'),
}
rows = []
for n, (k, (s, e)) in enumerate(rng.items()):
    t, g, a, so, tr = A[k]
    rows.append(dict(id=k, score=SCORE[n], lines=[s, e], page=PAGE[k] + '.png', type=t, given=g, action=a, solution=so, trap=tr,
                     answer=(KEY[n] if n < 24 else None)))
assert len(rows) == 29 and [r['id'] for r in rows] == list(A)
Path('output/261011/261011_english_20242F_assignments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding='utf8')
print(len(rows), rows[0]['lines'], rows[-1]['lines'])
