# 유닛 마무리 (261011): meta 렌더 필드 갱신 · verify_log transcribe(렌더) 행 · classify 행 append · 감사 파일 작성.
# 사용: python output/261011/finalize_unit.py <corpus_id> <report.md> <audit_note.txt>
#   audit_note.txt = 감사 C축 관측 본문(수기). 판정은 gate.json pass + note 첫 줄의 'VERDICT: PASS|PASS(BLOCKED n)'.
import json, re, sys
from pathlib import Path
sys.path.insert(0, 'tools')
from textpatch import read, write, append_lines

u, report, notef = sys.argv[1], sys.argv[2], sys.argv[3]
key = u.replace('EX-', '').replace('-', '_')
ap = Path('output/261011/261011_%s_assignments.json' % key)
gate = json.loads(ap.with_name(ap.name.replace('_assignments', '_gate')).read_text(encoding='utf8'))
assert gate['pass'], 'gate not pass'
render = json.loads(Path('output/261011/render_%s.json' % u).read_text(encoding='utf8'))
n = render['page_count']
note = Path(notef).read_text(encoding='utf8').strip()
verdict = note.splitlines()[0].replace('VERDICT:', '').strip()
unit = Path('corpus') / u

# meta
mp = unit / 'meta.yml'
t, nl, b, st = read(str(mp))
t2 = re.sub(r'^pages:.*$', 'pages: %d # 표지 포함 렌더 실측(261011)' % n, t, count=1, flags=re.M)
t2 = re.sub(r'^render_dpi:.*$', 'render_dpi: 160', t2, count=1, flags=re.M)
t2 = re.sub(r'^render_tool:.*$', 'render_tool: "HWP CreatePageImage + Pillow PNG (261011)"', t2, count=1, flags=re.M)
m = re.search(r'^method:\s*"?(.*?)"?\s*$', t2, re.M)
if m and '261011' not in m[1]:
    t2 = t2[:m.start()] + 'method: "%s; 261011 시스템 직접 정제(사용자 승인 D2) — 페이지 렌더·이미지 대조, 본문 수정 0"' % m[1].replace('"', "'") + t2[m.end():]
write(str(mp), t2, nl, b)

vl = str(unit / 'verify_log.tsv')
existing = Path(vl).read_text(encoding='utf-8-sig')
rows = []
if '261011' not in existing or 'CreatePageImage' not in existing:
    rows.append('\t'.join(['2026-10-11', 'transcribe', '페이지 이미지 p01~p%02d' % n, 'transcribed',
                           'corpus/_images/%s/p01~p%02d.png; output/261011/render_%s.json(sha256)' % (u, n, u),
                           '사용자 승인 D2(261011) 시스템 직접 정제: HWP CreatePageImage 160dpi %d면 렌더 후 transcript 전 문항을 이미지와 대조. 본문 수정 0. 유형·정답 판단 없음' % n,
                           'high', 'main-loop']))
if '\tclassify\t' in existing:
    raise SystemExit('classify rows already exist — refuse duplicate')
for r in json.loads(ap.read_text(encoding='utf8')):
    rows.append('\t'.join(['2026-10-11', 'classify', r['id'], r['type'] + ' proposal',
                           'corpus/_images/%s/%s; transcript.md L%d-%d' % (u, r['page'], r['lines'][0], r['lines'][1]),
                           '원본 직독;%s;author-selfcheck;Claude Opus 5.5' % Path(report).name, 'high', 'type-proposer']))
append_lines(vl, rows, sep='\t')

audit = Path('analysis/refine/261011_%s_intake_audit.md' % u)
audit.write_bytes(('# %s 정합성 감사 (261011)\n\n- 감사자: 메인 루프 (Claude Code = claude-opus-5-5), type-extractor 260914 지침. **author-selfcheck** — 같은 세션이 D2 직접 정제(렌더)를 했으므로 독립 감사 아님.\n- 판정: **%s**\n\n'
                   '| 축 | 결과 |\n|---|---|\n| A 완비 | transcript·meta·verify_log·pNN.png %d장(HWP PageCount) 존재. 렌더 증거 output/261011/render_%s.json |\n'
                   '| B 전수 대조 | meta items N=%d = 배정 M=%d, 중복 0, 배점 합 %s (gate: output/261011/%s) |\n'
                   '| C·D | 아래 관측. transcript 분류 누출 0 |\n\n%s\n' % (u, verdict, n, u, gate['N_meta'], gate['M'], gate['score_total'],
                                                                 ap.name.replace('_assignments', '_gate'), '\n'.join(note.splitlines()[1:]))).encode('utf8'))
print(u, 'meta/verify_log/audit done; rows appended', len(rows))
