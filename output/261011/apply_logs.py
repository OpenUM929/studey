# 261011 과목별 반영 후 HARVEST_LOG·EXTRACTION_LOG append. 사용: python output/261011/apply_logs.py SC|IN|HI
import sys
sys.path.insert(0, 'tools')
from textpatch import append_lines

NOTE = 'accepted_astra_analysis(D1 261011);opus_reconsolidated;not_independent_audit;ID_unissued'
H = {
    'SC': [
        ('EX-science-20241M', '-', 'science:UN-01(관측 서술1);나머지 27문항 기존 출제 빈도 기재와 일치', 'catalog_apply:261011_02 §1;item_level_confirm'),
        ('EX-science-20241F', '-', 'science:MC-03(3·단답2),BI-03(단답5),ER-03(20),BI-06(관측 단답4)', 'catalog_apply:261011_02 §1;08-P15 partial resolved'),
        ('EX-science-20251M', '-', 'science:UN-02(서술2),BI-04(서술5),MC-02(서술7),MC-03(서술8),BI-07(관측 서술6)', 'catalog_apply:261011_02 §1'),
        ('EX-science-20251F', '-', 'science:GB-01(1),GT-03(9),BI-02(22),BI-03(23·24·단답5),BI-05(단답4),GB-03(관측 단답1),GT-01(관측 단답2)', 'catalog_apply:261011_02 §1;08-P15 partial resolved'),
        ('EX-science-20242F', 'NEW-SC-u,v,w,y,aa,ab,ac', 'science:NEW-SC-f,i,j,p 보강', 'catalog_apply:261011_02 §2;2015 개정 세대'),
        ('EX-science-20252F', 'NEW-SC-u,v,w,x,y,z,aa,ab,ac', 'science:NEW-SC-f,g,j 보강;관측목록 선택14', 'catalog_apply:261011_02 §2'),
    ],
    'IN': [
        ('EX-info-20252F', 'NEW-IN-a,b,c,d,e', 'info:IN-19(2),IN-20(3),IN-21(4),IN-12,IN-08,IN-06,IN-07 각1;IN-19~21 검증(부교재)→검증(E-IN1);관측 선택7', 'catalog_apply:261011_03'),
    ],
    'HI': [
        ('EX-history-20241M', '-', 'history:F-01~F-08 번호 기재,NEW-HI-3(25)', 'catalog_apply:261011_04 §1'),
        ('EX-history-20251M', '-', 'history:F-01~F-08 번호 기재,NEW-HI-1(12),NEW-HI-2(6),NEW-HI-3(5·7·8·11·16·20)', 'catalog_apply:261011_04 §1'),
        ('EX-history-20241F', 'NEW-HI-Ea(영역)', 'history:F 번호 기재,NEW-HI-2(9·12·17·18),NEW-HI-3(7),NEW-HI-5(13)', 'catalog_apply:261011_04 §1·§2'),
        ('EX-history-20251F', '-', 'history:F 번호 기재,E-6 근거목록 전건 배정,NEW-HI-1(18),NEW-HI-2(5),NEW-HI-3(4관측·12·13);7·11 주배정 F-07·F-02(E-HI3)', 'catalog_apply:261011_04 §1·§2-a;classify 30행 261011 append'),
    ],
}
E = {
    'SC': '''
## 261011 통합과학 6유닛 반영 (기존 행 보존)
- EX-science-20241M·20241F·20251M·20251F·20242F·20252F 185/185문항: Astra 문항별 분석(261008_05·_08~_12)을 사용자 결정 D1로 수용, Opus가 output/261011/261011_02로 재통합 → 사용자 승인(E1~E4 권고대로) → science.md append 172줄(삭제 0).
- 1학기: 출제 빈도 보강 15문항, 단독 5문항 기존 유형 관측, 미유형화 08-P15 중 24기말 3·단답2·25기말 9 해소. 2학기 기말: 신규 후보 NEW-SC-u~z·aa~ac 9종, 기존 후보 f·g·i·j·p 보강, 관측 목록 1.
- 검증: verify_science_<unit>.py 6건 exit 0(N=M, 각 100점), build_catalog_index.py --check OK(157). 신규 ID 0, 독립 감사 0, Tier 확정 0.''',
    'IN': '''
## 261011 정보 20252F 반영 (기존 행 보존)
- EX-info-20252F 25/25문항: Astra 분석(261008_13) 수용(D1), Opus 재정리 output/261011/261011_03 → 사용자 승인(E-IN1·E-IN2) → info.md append. 기존 7유형 13문항 보강, IN-19~21 상태 검증(부교재)→검증, 신규 후보 NEW-IN-a~e, 관측 목록 1(선택 7).
- 검증: verify_info_20252F.py pass(N=M=25, 100점), build_catalog_index.py --check. 신규 ID 0, 독립 감사 0.''',
    'HI': '''
## 261011 한국사 1학기 24·25 4유닛 반영 (기존 행 보존)
- EX-history-20241M·20251M·20241F·20251F 114/114문항: Astra 분석(261008_14~_17) 수용(D1), Opus 재정리 output/261011/261011_04 → 사용자 승인(E-HI1~3) → history.md append. F 유형 출제 빈도 번호 기재, 조선 후기 영역 후보 NEW-HI-Ea, E-6 근거 목록 전건 배정, 후보 NEW-HI-1·2·3·5 보강.
- 20251F classify 30행은 261011 Opus append(261008 보고서가 인용한 verify·gate 파일 부재 → output/261011/verify_history_20251F.py 재작성). 신규 ID 0, 독립 감사 0.''',
}

k = sys.argv[1]
rows = ['\t'.join(['261011', cid, new, freq, '-', 'pending_ID_curriculum_Tier', note + ';' + NOTE]) for cid, new, freq, note in H[k]]
append_lines('corpus/HARVEST_LOG.tsv', rows, sep='\t')
append_lines('analysis/EXTRACTION_LOG.md', E[k].split('\n'))
print(k, 'HARVEST +%d, EXTRACTION +%d' % (len(rows), len(E[k].split('\n'))))
