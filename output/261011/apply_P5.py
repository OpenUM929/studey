# 261012 P5 승인분 중 이 작업 범위 안의 카탈로그 append (Q3-c 통합사회 F-07 회차 구조 문안 · Q3-d 영어 후보 NEW-EN-a).
# 사용자 승인 261012(analysis/rev/261012_type_closeout_decisions.md Q2·Q3 「전부 권고대로」). append-only, ID 발부 0.
import sys
sys.path.insert(0, 'output/261011')
from apply_lib import Doc

R = 'analysis/rev/261012_type_closeout_decisions.md'
s = Doc('analysis/catalog/social.md')
s.append_block('## 유형 F-07:', [
    '- 회차 구조 문안 정정(261012 — %s Q3-c, 사용자 승인; 위 「매 시험 서답형 4문항」 문안과 260825 판정 10-P5 문안은 보존): '
    '서답 영역 실측 — 중간 = 서술형 40점(2024-1M·2024-2M·2025-1M 4×10, 2025-2M 5문항 40점) · '
    '기말 = 단답·서답 20점(2024-1F·2024-2F·2025-1F 4×5, 2025-2F 5×4) · 2026-1M·2026-1F 단답 3문항. '
    '서답 칸의 문항이라도 골격이 지도·통계·수치 추론이면 F-05·NEW-SO-c·f·g로 배정한다(E-SO2) — F-07 문항 수는 서답 문항 수와 같지 않다' % R])
print('social +%d' % s.save())
e = Doc('analysis/catalog/english.md')
e.insert_before_line('### 유형 NEW-EN-b:', [
    '### 유형 NEW-EN-a: 요약문 속 문맥상 부적절한 낱말 찾아 고쳐 쓰기',
    '- 상태: 후보 (ID 미발부 — 1회차라 보류, %s Q1·Q3-d) / 중요도(제안): ★(기출 1회)' % R,
    '- 출제 빈도: 2026-1F 단답3(3점 = 번호 1 + 고친 단어 2)',
    '- 패턴: 선택형과 공유한 지문의 요약문에 밑줄 ①~④ → 문맥상 부적절한 낱말의 번호를 쓰고 바르게 고쳐 쓴다(④ increase → decrease/reduce)',
    '- 경계: T-05(어휘 선택)는 위치만 고르고, W-02(어형 변화)는 빈칸을 채운다. 이 유형은 오류 위치 선택과 교정어 산출을 결합한다',
    '- 변형 축 ↔ 함정: (1회 — 축 등재 보류) / 함정: 앞 문장의 비교 표현(② harder … alone)을 틀린 것으로 오인 — 응시본 필기 easier가 이 함정',
    '- 이력: 261012 등재(후보) — Astra 분석 output/261007/261007_04 단답3을 Opus가 transcript L641-654로 재확인(D1). %s Q3-d 승인' % R,
    ''])
print('english +%d' % e.save())
