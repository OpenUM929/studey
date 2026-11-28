# 261012 Opus 독립 검토(261012_01~03) 반영 — 사용자 승인 261012 「전부 반영」·「기존 유형의 변형 축으로 기록」.
# 분석 보고서에 정정 절 append(검토표 행을 형식 변환만), 카탈로그 append, 원장 classify 정정 1행. 기존 줄 보존.
import re, sys, collections
sys.path.insert(0, 'tools'); sys.path.insert(0, 'output/261011')
from textpatch import append_lines
from apply_lib import Doc

REV = {'social': ['output/261012/261012_01_review_social_2024-1.md', 'output/261012/261012_02_review_social_2025-1.md'],
       'korean': ['output/261012/261012_03_review_korean_inferred.md']}
REP = {('social', '20241M'): '261011_32', ('social', '20241F'): '261011_33', ('social', '20251M'): '261011_34', ('social', '20251F'): '261011_35',
       ('korean', '20241M'): '261011_28', ('korean', '20241F'): '261011_29', ('korean', '20251M'): '261011_30', ('korean', '20251F'): '261011_31'}
by = collections.OrderedDict()
for subj, files in REV.items():
    for f in files:
        L = open(f, encoding='utf-8').read().split('\n')
        hdr = None
        for l in L:
            if l.startswith('| 유닛·문항'):
                hdr = [c.strip() for c in l.strip('|').split('|')]
            elif hdr and re.match(r'^\| *20\d{3}[MF]', l):
                cells = [c.strip() for c in l.strip().strip('|').split('|')]
                row = dict(zip(hdr, cells))
                unit = row['유닛·문항'].split()[0]
                by.setdefault((subj, unit), []).append((f, row))
n = 0
for (subj, unit), rows in by.items():
    rep = 'output/261011/%s_type_analysis_EX-%s-%s.md' % (REP[(subj, unit)], subj, unit)
    out = ['', '## 5. 261012 독립 검토 반영 (Opus 깨끗한 컨텍스트 — %s, 사용자 승인 261012)' % ', '.join(sorted({r[0].split('/')[-1] for r in rows})), '',
           '위 §3 「열린 문제」의 해당 문항을 원본 이미지로 대조한 결과다. §4 표의 해당 행은 보존하고 아래가 우선한다.', '',
           '| 문항 | 판정 | 풀이 골격(검토) | 함정(검토) | 비고 |', '|---|---|---|---|---|']
    for f, r in rows:
        verdict = r.get('판정', '')
        note = r.get('비고', '') or r.get('기존 추론 오류 여부', '')
        out.append('| %s | %s | %s | %s | %s |' % (r['유닛·문항'], verdict, r.get('풀이 골격', ''), r.get('함정', ''), note))
    append_lines(rep, out)
    n += len(rows)
    print(rep, '+%d rows' % len(rows))
print('total reviewed rows', n)

# 원장: 유형 변경 1건
append_lines('corpus/EX-social-20251M/verify_log.tsv', ['\t'.join(['2026-10-12', 'classify', '선택4', 'F-02 proposal (supersedes F-04)',
    'corpus/_images/EX-social-20251M/p02.png; output/261012/261012_02_review_social_2025-1.md',
    '가옥 그림 2장 + <보기>만 제시 — 기후 그래프 없음, F-04 패턴 불일치(Opus 독립 검토);user_approved_261012;Claude Opus 5.5', 'high', 'main-loop'])], sep='\t')

R1, R2, R3 = '261012_01', '261012_02', '261012_03'
s = Doc('analysis/catalog/social.md')
s.append_block('## 유형 F-02:', [
    '- 출제 빈도 보강(261012 — %s, 사용자 승인): 2025-1M 4(F-04에서 이동 — 가옥 경관 그림 + <보기>)' % R2,
    '- 변형 축 보강(261012 — %s, 사용자 승인): **자료 없는 지식 판정** — 제시문 없이(2024-1M 19·21†) 또는 문서명 표만으로(15†) 진술의 옳고 그름을 판정 ↔ 일반론으로 성립하는 진술을 발문 조건 없이 고름' % R1])
s.append_block('## 유형 F-04:', ['- 정정(261012 — %s, 사용자 승인): 위 1학기 빈도 줄의 「2025-1M 4」는 기후 그래프가 없는 가옥 그림 문항이라 F-02로 옮긴다. 기존 기재는 보존' % R2])
s.append_block('### 유형 NEW-SO-c:', ['- 주의(261012 — %s): 2025-1F 7 <보기> ㅁ 「도시화의 시기는 (나)가 빠르다」는 시간 순서로 읽으면 지도 화살표와 충돌한다. 공식 키는 「진행 정도」로 읽어야 성립 — 변형 출제 시 문언을 모호하지 않게 쓴다' % R2])
tail = ['', '## 261012 반영 — 선지 대조 미완(E-SO4) 해제 (%s·%s, 사용자 승인)' % (R1, R2), '',
        '- Opus 깨끗한 컨텍스트 검토로 2024-1M 19 · 2024-1F 2 · 2025-1M 5 · 2025-1F 12 = 38문항 선지 대조를 마쳤다(판독 불가 0). 위 빈도 줄들의 「선지 대조 미완」 표지는 해제한다 — 함정·대표 예시 근거로 쓸 수 있다.',
        '- 풀이 골격 정정 4(2024-1M 3·5·6·12)·함정 정정 8(2024-1M 2·11·17·22, 2024-1F 2·8, 2025-1M 6, 2025-1F 6)은 분석 보고서 261011_32~35 §5가 우선한다.',
        '- 주의: 2024-1F 2는 정의 3분류(분배적·교정적·교환적) 용어를 전제한다 — 대표 예시로 쓸 때 출판사 용어를 확인한다.']
k = len(s.lines) - 1 if s.lines[-1] == '' else len(s.lines); s.lines[k:k] = tail; s.added += len(tail)
print('social +%d' % s.save())
kd = Doc('analysis/catalog/korean.md')
kd.append_block('## 유형 K-07:', ['- 경계(261012 — %s, 사용자 승인): 고전 수필(2024-1F 14 「수오재기」†)도 이 유형으로 받는다 — 정의의 「고전소설·고전시가」에 수필이 없지만 가장 가까운 유형. 새 후보는 만들지 않는다' % R3])
tail = ['', '## 261012 반영 — 작성자 추론 오답 근거 15문항 재검토 (%s, 사용자 승인)' % R3, '',
        '- 2024-1M 2 · 2024-1F 6·10·11·13·14·15 · 2025-1M 4·6·7·8·11·12 · 2025-1F 4·8: 유형 변경 0. 기존 근거 오류 5(2024-1F 6·13·15, 2025-1F 4·8) — 분석 보고서 261011_28~31 §5가 우선한다.',
        '- 위 15문항의 「대표 예시 제외」는 해제한다.']
k = len(kd.lines) - 1 if kd.lines[-1] == '' else len(kd.lines); kd.lines[k:k] = tail; kd.added += len(tail)
print('korean +%d' % kd.save())
