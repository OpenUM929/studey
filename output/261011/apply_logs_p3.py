# 261011 P3-반영 과목별 HARVEST_LOG·EXTRACTION_LOG append. 사용: python output/261011/apply_logs_p3.py MA|EN|KO|SO|HI2
import sys
sys.path.insert(0, 'tools')
from textpatch import append_lines

NOTE = 'opus_analysis(D2 direct refine 261011);user_approved;not_independent_audit;ID_unissued'
H = {
    'MA': [
        ('EX-math2-20252F', 'NEW-SM2-C,D,E,F,G,H,I,J,K,L', 'math2:후보 블록 신설(2025-2F 23문항 전부)', 'catalog_apply:261011_15 §2-a;E-MA1~3'),
        ('EX-math1-20242F', 'NEW-SM2-M(†)', 'math1:SM-15(16·17·18),SM-16(19),NEW-SM-F(14·15),NEW-SM-I(20),NEW-SM-J(1·13);math2 †:K(2~7·9·12),L(8·10·11),I(22),M(21)', 'catalog_apply:261011_15 §2·§3;D1=SM2 연장'),
    ],
    'EN': [
        ('EX-english-20242F', 'NEW-EN-b', 'english:T-01~T-10·T-12·W-02·W-03 번호 기재(29)', 'catalog_apply:261011_16;선택2 예시 제외'),
        ('EX-english-20252F', '-', 'english:T-01~T-10·T-12·W-01~W-03 번호 기재(33);T-03 사례 하위형 3회차', 'catalog_apply:261011_16;E-EN1·2'),
    ],
    'KO': [
        ('EX-korean-20242F', '-', 'korean:K-03·05·06·07·08·09·10·12,NEW-KO-B(16);A(14)·C(5·7) 기재 확인', 'catalog_apply:261011_17'),
        ('EX-korean-20252F', 'NEW-KO-F', 'korean:K-02(9~17),K-04(1~5·8),K-07·09·11·12,NEW-KO-E(20~22, 축 확장)', 'catalog_apply:261011_17;E-KO1·2'),
    ],
    'SO': [
        ('EX-social-20242F', 'NEW-SO-g', 'social:F-01·F-02·F-07,NEW-SO-b(2·15),c(8~11·20),f(16)', 'catalog_apply:261011_18'),
        ('EX-social-20252F', 'NEW-SO-h,i', 'social:F-02·F-05·F-07,NEW-SO-b(17·22),c(2·3·6·8·단답1·2),f(20·21·단답5)', 'catalog_apply:261011_18;E-SO1·2'),
    ],
    'HI2': [
        ('EX-history-20242F', '-', 'history:F-01~F-08 2학기 기재,NEW-HI-2(3·9·13·19·21),NEW-HI-3(17);일제강점기→E-6(E-HI4)', 'catalog_apply:261011_19'),
        ('EX-history-20252F', 'NEW-HI-Eb(영역)', 'history:F-01·02·03·07·08,NEW-HI-1(15),NEW-HI-2(5·12·21),NEW-HI-3(1);F-07 헌법 판별 축(E-HI6)', 'catalog_apply:261011_19;E-HI4~6'),
    ],
}
E = {
    'MA': '''
## 261011 수학 2학기 기말 2유닛 반영 (기존 행 보존)
- EX-math2-20252F 23 · EX-math1-20242F 22 = 45/45문항: Opus 직접 정제(D2)·문항별 분석(261011_05·_14, 작성자 계산 키 일치 23/23·22/22) → 갱신안 output/261011/261011_15 → 사용자 승인(E-MA1~3) → math2.md +138줄(후보 NEW-SM2-C~N 12종, 머리 실측 1줄, 추세), math1.md +6줄(경우의 수 빈도 5, 이관 메모). D1(2024-2M 접두어)은 SM2 연장으로 종결.
- 반영 시 정정: 배점대 C·E·H는 2024-2M 원표 산입(갱신안 값 정정), 중요도 별표는 D3 미결이라 현행 회수 + † 병기. 신규 ID 0, 독립 감사 0.''',
    'EN': '''
## 261011 영어 2학기 기말 2유닛 반영 (기존 행 보존)
- EX-english-20242F 29 · 20252F 33 = 62/62문항: 문항별 분석(261011_06·_07) → 갱신안 261011_16 → 사용자 승인(E-EN1·2) → english.md append. 빈도 번호 기재, T-03 사례 하위형·T-12 이론→사례 축, W-01 배치 가이드 예외, 후보 NEW-EN-b. 신규 ID 0.''',
    'KO': '''
## 261011 국어 2학기 기말 2유닛 반영 (기존 행 보존)
- EX-korean-20242F 30 · 20252F 31 = 61/61문항: 문항별 분석(261011_08·_09) → 갱신안 261011_17 → 사용자 승인(E-KO1·2) → korean.md append. 빈도 번호 기재, NEW-KO-A·C 기재 확인, NEW-KO-E 비교 대상 축, 후보 NEW-KO-F(매체 첫 관측). 신규 ID 0.''',
    'SO': '''
## 261011 통합사회 2학기 기말 2유닛 반영 (기존 행 보존)
- EX-social-20242F 24 · 20252F 27 = 51/51문항: 문항별 분석(261011_10·_11) → 갱신안 261011_18 → 사용자 승인(E-SO1·2) → social.md append. 빈도 번호 기재, NEW-SO-b·c·f 축 보강, 후보 NEW-SO-g·h·i. 신규 ID 0.''',
    'HI2': '''
## 261011 한국사 2학기 기말 2유닛 반영 (기존 행 보존)
- EX-history-20242F 26 · 20252F 29 = 55/55문항: 문항별 분석(261011_12·_13) → 갱신안 261011_19 → 사용자 승인(E-HI4~6) → history.md append. 일제 강점기 = E-6 귀속, 현대사 영역 후보 NEW-HI-Eb, F-07 헌법 판별 축, 2학기 시간 범위 줄. 신규 ID 0.''',
}

k = sys.argv[1]
rows = ['\t'.join(['261011', cid, new, freq, '-', 'pending_ID_curriculum_Tier', note + ';' + NOTE]) for cid, new, freq, note in H[k]]
append_lines('corpus/HARVEST_LOG.tsv', rows, sep='\t')
append_lines('analysis/EXTRACTION_LOG.md', E[k].split('\n'))
print(k, 'HARVEST +%d, EXTRACTION +%d' % (len(rows), len(E[k].split('\n'))))
