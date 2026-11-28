# 한국사 20251F classify 30행 원장 append (261011, D1 수용, textpatch read/write로 개행·BOM 보존)
import sys, json
from pathlib import Path
sys.path.insert(0, 'tools')
from textpatch import read, write, _check_mixed
p = 'corpus/EX-history-20251F/verify_log.tsv'
gate = json.loads(Path('output/261011/261011_history_20251F_gate.json').read_text(encoding='utf8'))
assert gate['pass'], 'gate not PASS'
rows = json.loads(Path('output/261008/261008_history_20251F_assignments.json').read_text(encoding='utf8'))
lf, nl, bom, st = read(p)
_check_mixed(p, st, nl, False)
if '\tclassify\t' in lf:
    sys.exit('classify rows already present; refusing duplicate append')
out = []
for r in rows:
    lo, hi = r['lines']
    out.append('\t'.join(['2026-10-11', 'classify', r['id'], r['type'] + ' proposal',
        '%s; transcript.md L%d-%d' % (r['page_path'], lo, hi),
        '원본 직독;261008_17_type_analysis_EX-history-20251F.md(2026-10-08 분석);author-selfcheck;Codex/OMX gpt-6-astra;261011 사용자 수용(D1) 후 Claude Opus N=M 재검증 261011_history_20251F_gate.json',
        'high', 'type-proposer']))
assert all(len(x.split('\t')) == 8 for x in out) and len(out) == 30
if not lf.endswith('\n'): lf += '\n'
write(p, lf + '\n'.join(out) + '\n', nl, bom)
print('appended', len(out), 'newline', repr(nl), 'stats', st)
