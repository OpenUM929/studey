# 261011 P4-반영 과목별 HARVEST_LOG·EXTRACTION_LOG append. 사용: python output/261011/apply_logs_p4.py MA|EN|KO|SO
import sys
sys.path.insert(0, 'tools')
from textpatch import append_lines

NOTE = 'opus_analysis(D2 direct refine 261011);user_approved_261012;not_independent_audit;ID_unissued'
SUBJ = {
    'MA': ('math1', '261011_36', 'E-MA4·5', '20~23', (22, 23, 22, 23),
           'math1.md +35줄(빈도 27·축 6·조합 가이드 2), math2.md +14줄(2024-1F 도형의 방정식 SM2 † 근거). 2024-1M 공식 키 미확보 — 작성자 계산값 명시, 17번 대표 예시 제외'),
    'EN': ('english', '261011_37', 'E-EN3·4', '24~27', (32, 29, 28, 31),
           'english.md 빈도 16·축 7·조합 관찰 절. T-03 다중 밑줄 축, T-09 현행 4회차 연속 0 기록'),
    'KO': ('korean', '261011_38', 'E-KO3·4', '28~31', (27, 30, 29, 32),
           'korean.md 빈도 13·정정 2·경계 1·축 5·추세 절. 시나리오는 K-08 축(후보 신설 안 함)'),
    'SO': ('social', '261011_39', 'E-SO3·4', '32~35', (28, 24, 24, 24),
           'social.md 빈도 10(선지 대조 미완 번호 병기)·정정 2·축 5·추세 절'),
}
UNITS = ('20241M', '20241F', '20251M', '20251F')
k = sys.argv[1]
s, R, dec, an, ns, desc = SUBJ[k]
rows = ['\t'.join(['261011', 'EX-%s-%s' % (s, u), '-', '%s:1학기 문항별 빈도 기재(%d)' % (s, n), '-',
                   'pending_ID_curriculum_Tier', 'catalog_apply:%s;%s;%s' % (R, dec, NOTE)]) for u, n in zip(UNITS, ns)]
append_lines('corpus/HARVEST_LOG.tsv', rows, sep='\t')
E = ['', '## 261011 %s 1학기 4유닛 반영 (기존 행 보존)' % s,
     '- %s = %d/%d문항: 문항별 분석(261011_%s) → 갱신안 output/261011/%s → 사용자 승인 261012(%s) → %s. 신규 ID 0, 독립 감사 0.'
     % (' · '.join('EX-%s-%s %d' % (s, u, n) for u, n in zip(UNITS, ns)), sum(ns), sum(ns), an, R, dec, desc)]
append_lines('analysis/EXTRACTION_LOG.md', E)
print(k, 'HARVEST +%d, EXTRACTION +%d' % (len(rows), len(E)))
