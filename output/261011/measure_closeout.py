# 261012 P6 기준선 재측정 — EX 유닛별 meta items · verify_log classify 행 · 분석 보고서 · intake 감사 파일.
import glob, os, re, json, collections
rows = []
for d in sorted(glob.glob('corpus/EX-*')):
    uid = os.path.basename(d)
    meta = open(os.path.join(d, 'meta.yml'), encoding='utf-8-sig').read() if os.path.exists(os.path.join(d, 'meta.yml')) else ''
    m = re.search(r'^items:\s*(\d+)', meta, re.M)
    n = int(m.group(1)) if m else -1
    vl = os.path.join(d, 'verify_log.tsv')
    cls = set(); summ = 0; refs = set(); partial = False
    if os.path.exists(vl):
        for line in open(vl, encoding='utf-8-sig'):
            f = line.rstrip('\r\n').split('\t')
            if len(f) > 4 and f[1] == 'classify':
                mm = re.search(r'(\d+)\s*/\s*(\d+)', f[2])
                if 'partial' in f[3]:
                    partial = True
                elif (mm and mm.group(1) == mm.group(2)) or re.search(r'~|전체|^전 |문항\)|\(\d+\)$', f[2]):
                    summ = -2  # 전 문항 요약 행(260831~261007 형식)
                elif f[3].split()[0] not in ('withdrawn', 'superseded'):
                    cls.add(f[2])
                for x in re.findall(r'output/26\d+/[^ ;§]+\.md|26\d{4}_\d+_type_analysis[^ ;§]*\.md', f[4] + ';' + f[5]):
                    refs.add(x)
    rep = sorted(set(glob.glob('output/26*/*type_analysis*%s*.md' % uid)) | refs)
    if summ == -2 and len(cls) < n: cls = set(range(n))
    st = 'partial' if partial else ('full' if len(cls) >= n else 'short')
    aud = sorted(glob.glob('analysis/refine/*%s*intake_audit*.md' % uid))
    rows.append((uid, n, len(cls), len(rep), len(aud), st))
subj = collections.OrderedDict()
for uid, n, c, r, a, st in rows:
    s = uid.split('-')[1]
    t = subj.setdefault(s, [0, 0, 0, 0])
    t[0] += 1; t[1] += n; t[2] += min(c, n) if st == 'full' else 0; t[3] += 1 if r else 0
print('units', len(rows), 'items', sum(r[1] for r in rows), 'full-classified units', sum(r[5] == 'full' for r in rows), 'partial', [r[0] for r in rows if r[5] == 'partial'], 'short', [r[0] for r in rows if r[5] == 'short'], 'no intake audit', [r[0] for r in rows if not r[4]])
for s, t in subj.items(): print('%-8s units %2d items %4d classify %4d reports %2d' % (s, *t))
print('--- per unit (uid, items, classify_ids, reports, intake_audits)')
for r in rows: print('%-22s %3d %3d %d %d %s' % r)
json.dump(rows, open('output/261011/261012_closeout_measure.json', 'w', encoding='utf-8'), ensure_ascii=False)
