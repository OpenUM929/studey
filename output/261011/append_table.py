# 분석 보고서에 문항별 표 append (assignments.json 형식 변환만, LF 바이트 쓰기). 사용: append_table.py <report.md> <assignments.json>
import json, sys
rep, ap = sys.argv[1], sys.argv[2]
rows = json.load(open(ap, encoding='utf8'))
e = lambda s: ('' if s is None else str(s)).replace('|', '\|')
out = ['| 문항·배점 | 근거 | 주어진 것 | 요구 행동 | 풀이 골격 | 함정 | 유형 | 정답 |', '|---|---|---|---|---|---|---|---|']
for r in rows:
    out.append('| %s (%s) | transcript L%d–%d; %s | %s | %s | %s | %s | %s | %s |' % (
        r['id'], r['score'], r['lines'][0], r['lines'][1], r['page'][:-4], e(r['given']), e(r['action']), e(r['solution']), e(r['trap']), r['type'], e(r.get('answer'))))
with open(rep, 'ab') as f:
    f.write(('\n'.join(out) + '\n').encode('utf8'))
print(len(rows))
