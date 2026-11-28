"""맹목 풀이 묶음 생성: python packets.py 4 5  (인자 없으면 1~5 전부)"""
import sys, build
SL = {1: ["NW", "CM", "MO"], 2: ["TR", "SU"], 3: ["SO", "SE"], 4: ["VA", "IF", "LP", "LI"], 5: ["BF", "FN", "DI"]}
units = {m.CODE: m for m in build.load_units()}
R = {"R3A": ['CM-03', 'CM-06', 'CM-09', 'CM-12', 'CM-16', 'CM-18', 'CM-22', 'CM-24', 'CM-25', 'TR-06', 'TR-08', 'TR-09', 'TR-11', 'TR-19', 'TR-20', 'TR-22', 'SU-02', 'SU-03', 'SU-04', 'SU-07', 'SU-17', 'SU-22', 'SO-12', 'SO-16', 'SO-22', 'SO-23', 'SO-25', 'SO-27', 'SO-28', 'SE-02', 'SE-08', 'SE-15', 'SE-16', 'NW-19', 'NW-22', 'NW-23', 'MO-12'], "R3B": ['VA-01', 'VA-11', 'LP-05', 'LP-06', 'LP-07', 'LP-09', 'LP-10', 'LP-11', 'LP-12', 'LP-13', 'LP-14', 'LI-01', 'LI-04', 'BF-03', 'BF-06', 'BF-08', 'BF-10', 'FN-01', 'FN-02', 'FN-04', 'FN-05', 'FN-06', 'FN-07', 'FN-08', 'FN-09', 'FN-12', 'FN-13', 'FN-16', 'DI-01', 'DI-02', 'DI-03', 'DI-04', 'DI-06', 'DI-09'], "R2": ["NW-21", "SE-17", "CM-19", "CM-21", "TR-16", "SO-26", "VA-03", "VA-06", "VA-08", "VA-10", "VA-11", "VA-16", "VA-17", "IF-11", "IF-13", "LP-02", "LP-08", "LP-16", "LI-05", "LI-06", "LI-08", "LI-12", "LI-14", "LI-15", "LI-16", "BF-01", "BF-11", "BF-15", "FN-04", "FN-11", "FN-12", "FN-16", "DI-12", "DI-13", "DI-14"], "R1": ["NW-20", "NW-21", "CM-23", "MO-13", "TR-13", "TR-15", "TR-20", "TR-23", "SU-14", "SU-19", "SO-07", "SO-15", "SO-17", "SE-06", "SE-13", "SE-17"]}
byid = {it["id"]: it for it in build.all_items(list(units.values()))}
for rn, ids in R.items():
    if rn not in sys.argv[1:]: continue
    q = [f"# 재풀이 묶음 {rn} — 문제만 (1차 맹목 풀이 지적 반영 후 내용이 바뀐 문항)", ""] + [build.md_item(byid[i]) for i in ids]
    a = [f"# 재풀이 묶음 {rn} — 작성자 정답·해설 (답을 확정한 뒤에만 열 것)", "", "| ID | 난이도 | 정답 | 해설 |", "|---|---|---|---|"] + [f"| {i} | {byid[i]['tier']} | {build.ans_str(byid[i])} | {byid[i]['exp'].replace('|', '∣')} |" for i in ids]
    open(f"../_verify/{rn}_questions.md", "w", encoding="utf-8").write("\n".join(q) + "\n")
    open(f"../_verify/{rn}_answers.md", "w", encoding="utf-8").write("\n".join(a) + "\n")
    print(rn, len(ids))
for n in [int(x) for x in sys.argv[1:] if x.isdigit()] or ([] if any(not x.isdigit() for x in sys.argv[1:]) else SL):
    codes = SL[n]
    q = [f"# 맹목 풀이 묶음 S{n} — 문제만 ({'·'.join(codes)})", "", "> 정답·해설 없음. 각 문항을 먼저 스스로 풀어 답을 확정한 뒤에만 대조 파일을 연다.", ""]
    a = [f"# 맹목 풀이 묶음 S{n} — 작성자 정답·해설 (답을 확정한 뒤에만 열 것)", "", "| ID | 난이도 | 정답 | 해설 |", "|---|---|---|---|"]
    k = 0
    for c in codes:
        m = units[c]; q += [f"## {c}. {m.TITLE}", f"> 근거 자료: {m.BASIS}", ""]
        for t in build.TIERS:
            for it in m.ITEMS:
                if it["tier"] == t:
                    k += 1; q.append(build.md_item(it)); a.append(f"| {it['id']} | {it['tier']} | {build.ans_str(it)} | {it['exp'].replace('|', '∣')} |")
    open(f"../_verify/S{n}_questions.md", "w", encoding="utf-8").write("\n".join(q) + "\n")
    open(f"../_verify/S{n}_answers.md", "w", encoding="utf-8").write("\n".join(a) + "\n")
    print(f"S{n}", codes, k)
