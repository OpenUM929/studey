"""정보 기말 대비 문제은행·세트 빌드 + 검산.

사용: python build.py check   -> 전 문항 검산만
      python build.py all     -> 검산 + md/html/pdf 생성
문항 데이터: units/*.py 의 ITEMS (dict 리스트)
필드: id, tier(기본/표준/심화/최고), form(선택/단답), q(발문), code(선택), box(보기 박스, 선택),
      ch(선택지 5개, 선택형), ans(선택형=1~5, 단답형=문자열), exp(해설), src(근거), tid(유형 ID),
      run(True면 code 실행 결과로 검산), check(선택: 함수 -> 기대 정답 문자열/번호)
"""
import importlib.util, glob, os, sys, subprocess, re, html, json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.dirname(HERE)
UNIT_ORDER = ["NW", "CM", "TR", "SU", "MO", "SO", "SE", "VA", "IF", "LP", "LI", "BF", "FN", "DI"]
TIERS = ["기본", "표준", "심화", "최고"]
CIRCLED = "①②③④⑤"


def load_units():
    units = []
    for path in glob.glob(os.path.join(HERE, "units", "*.py")):
        spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        units.append(m)
    units.sort(key=lambda m: UNIT_ORDER.index(m.CODE))
    apply_type_map(units)
    rebalance(units)
    return units


def apply_type_map(units):
    """유형 태그 정본은 type_map.tsv(261128 사용자 승인). units/*.py의 tid는 작성 당시 초안 → tid_draft로 보존.
    문항 ID 집합이 지도와 정확히 같지 않으면 멈춘다(fail-closed)."""
    rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "type_map.tsv"), encoding="utf-8-sig") if l.strip() and not l.startswith("#")]
    tmap = {r[0]: r[1] for r in rows[1:]}
    assert len(tmap) == len(rows) - 1, "type_map.tsv 중복 ID"
    ids = {it["id"] for m in units for it in m.ITEMS}
    if ids != set(tmap):
        raise SystemExit(f"type_map.tsv 불일치: 지도에 없음 {sorted(ids - set(tmap))} · 은행에 없음 {sorted(set(tmap) - ids)}")
    for m in units:
        for it in m.ITEMS:
            if "tid_draft" not in it:
                it["tid_draft"] = it["tid"]
                it["tid"] = tmap[it["id"]]


CIRC = "①②③④⑤"


def _num(c):
    try:
        return float(str(c).strip())
    except ValueError:
        return None


def rebalance(units):
    """선택형 정답 위치 재배치 (261128 맹목 풀이 S3 지적: 정답 ① 126/185 편중).
    - 선지가 모두 숫자: 오름차순 정렬(2025 기출 관행)
    - ㄱㄴㄷ 조합·(가)~(마) 선지: 순서 고정
    - 그 밖: 정답을 가장 적게 쓰인 위치로 옮기고 나머지 선지는 원래 상대 순서 유지
    해설 속 선지 번호(①~⑤)도 같은 대응표로 바꾼다. 원래 정답 번호는 _orig_ans에 남긴다."""
    import hashlib
    sel = [it for m in units for it in m.ITEMS if it["form"] == "선택" and "_orig_ans" not in it]
    cnt = [0] * 5
    free = []
    for it in sel:
        it["_orig_ans"] = it["ans"]
        it["_orig_ch"] = list(it["ch"])
        ch = it["ch"]
        if all(_num(c) is not None for c in ch):
            order = sorted(range(5), key=lambda i: _num(ch[i]))
            _apply(it, order); cnt[it["ans"] - 1] += 1
        elif ch[0].startswith("ㄱ") or ch[0].startswith("(가)"):
            cnt[it["ans"] - 1] += 1
        else:
            free.append(it)
    for it in free:
        lo = min(cnt)
        cands = [p for p in range(5) if cnt[p] == lo]
        p = cands[int(hashlib.md5(it["id"].encode()).hexdigest(), 16) % len(cands)]
        others = [i for i in range(5) if i != it["ans"] - 1]
        order = others[:p] + [it["ans"] - 1] + others[p:]
        _apply(it, order); cnt[p] += 1


def fix_particles(text):
    """선지 번호를 바꾼 뒤 조사를 맞춘다. ①일·③삼은 받침 있음(은/이/을/과), ②이·④사·⑤오는 받침 없음(는/가/를/와)."""
    pairs = [("은", "는"), ("이", "가"), ("을", "를"), ("과", "와")]

    def f(m):
        d, p = m.group(1), m.group(2)
        batchim = d in "①③"
        for a, b in pairs:
            if p in (a, b):
                return d + (a if batchim else b)
        return m.group(0)
    return re.sub(r"([①②③④⑤])(은|는|이|가|을|를|과|와)(?=[\s.,·)]|$)", f, text)


def _apply(it, order):
    """order[new_pos] = old_index"""
    old2new = {old: new for new, old in enumerate(order)}
    it["ch"] = [it["ch"][i] for i in order]
    it["ans"] = old2new[it["ans"] - 1] + 1
    it["exp"] = fix_particles(it["exp"].translate({ord(CIRC[o]): CIRC[n] for o, n in old2new.items()}))
    assert it["ch"][it["ans"] - 1] == it["_orig_ch"][it["_orig_ans"] - 1]


def norm(s):
    return re.sub(r"\s+", " ", str(s).strip())


def run_code(code, stdin=""):
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", "-c", code], input=stdin, capture_output=True,
                       text=True, timeout=10, encoding="utf-8",
                       env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    if r.returncode != 0:
        return None, r.stderr.strip().splitlines()[-1] if r.stderr else "error"
    return r.stdout, None


def check_item(it):
    errs = []
    for k in ("id", "tier", "form", "q", "ans", "exp", "src", "tid"):
        if k not in it:
            errs.append(f"필드 누락 {k}")
    if errs:
        return errs
    if it["tier"] not in TIERS:
        errs.append("tier 값 오류")
    if it["form"] == "선택":
        ch = it.get("ch", [])
        if len(ch) != 5:
            errs.append(f"선택지 {len(ch)}개")
        if len(set(norm(c) for c in ch)) != len(ch):
            errs.append("선택지 중복")
        if not (isinstance(it["ans"], int) and 1 <= it["ans"] <= 5):
            errs.append("선택형 ans는 1~5")
    expected = None
    if it.get("run"):
        out, err = run_code(it["code"], it.get("stdin", ""))
        if it.get("expect_error"):
            expected = "오류"
            if err is None:
                errs.append("오류가 나야 하는데 정상 실행됨")
        elif err:
            errs.append(f"실행 오류: {err}")
        else:
            expected = norm(out)
    if "check" in it:
        expected = norm(it["check"]())
    if expected is not None:
        if it["form"] == "선택":
            if not it.get("ch_is_output", True):
                # check()는 작성 당시(재배치 전) 선지 순서 기준 번호를 돌려준다
                if expected != str(it.get("_orig_ans", it["ans"])):
                    errs.append(f"정답 번호 불일치: 기대 {expected}, 원래 ans {it.get('_orig_ans')}")
            else:
                cand = "아무것도 출력되지 않는다." if expected == "" else ("오류 발생" if expected == "오류" else expected)
                hits = [i + 1 for i, c in enumerate(it["ch"]) if norm(c) == cand]
                if hits != [it["ans"]]:
                    errs.append(f"정답 불일치: 기대 '{expected}' 일치 선지 {hits}, ans {it['ans']}")
        else:
            if norm(it["ans"]) != expected:
                errs.append(f"단답 불일치: 기대 '{expected}', ans '{it['ans']}'")
    return errs


def all_items(units):
    items = []
    for m in units:
        for it in m.ITEMS:
            it["_unit"] = m.CODE
            it["_title"] = m.TITLE
            items.append(it)
    return items


def do_check(units):
    items = all_items(units)
    ids = [it["id"] for it in items]
    dup = {i for i in ids if ids.count(i) > 1}
    bad = 0
    for it in items:
        e = check_item(it)
        if e:
            bad += 1
            print(f"[FAIL] {it['id']}: {'; '.join(e)}")
    if dup:
        print(f"[FAIL] ID 중복: {sorted(dup)}")
    ran = sum(1 for it in items if it.get("run"))
    chk = sum(1 for it in items if "check" in it)
    print(f"items={len(items)} run_verified={ran} sim_verified={chk} fail={bad} dup={len(dup)}")
    for m in units:
        c = {t: sum(1 for it in m.ITEMS if it["tier"] == t) for t in TIERS}
        print(f"  {m.CODE} {m.TITLE}: {len(m.ITEMS)}  " + " ".join(f"{t}{c[t]}" for t in TIERS))
    return bad == 0 and not dup


# ---------- 렌더링 ----------

def md_item(it, num=None, score=None):
    head = f"**{num}.**" if num else f"**{it['id']}** [{it['tier']} · {it['form']}형]"
    sc = f" [{score}점]" if score else ""
    lines = [f"{head} {it['q']}{sc}", ""]
    if it.get("box"):
        lines += ["> " + l for l in it["box"].strip("\n").split("\n")] + [""]
    if it.get("code"):
        lines += ["```python", it["code"].strip("\n"), "```", ""]
    if it["form"] == "선택":
        lines += [f"{CIRCLED[i]} {c}  " for i, c in enumerate(it["ch"])] + [""]
    return "\n".join(lines)


def ans_str(it):
    return CIRCLED[it["ans"] - 1] if it["form"] == "선택" else f"`{it['ans']}`"


def html_item(it, num=None, score=None):
    head = f"{num}." if num else f"{it['id']} <span class='tag'>[{it['tier']} · {it['form']}형]</span>"
    sc = f" <span class='sc'>[{score}점]</span>" if score else ""
    h = [f"<div class='item'><p class='q'><b>{head}</b> {html.escape(it['q'])}{sc}</p>"]
    if it.get("box"):
        h.append("<div class='box'>" + "<br>".join(html.escape(l) for l in it["box"].strip("\n").split("\n")) + "</div>")
    if it.get("code"):
        h.append(f"<pre>{html.escape(it['code'].strip(chr(10)))}</pre>")
    if it["form"] == "선택":
        h.append("<div class='ch'>" + "".join(f"<span>{CIRCLED[i]} {html.escape(c)}</span>" for i, c in enumerate(it["ch"])) + "</div>")
    h.append("</div>")
    return "\n".join(h)


CSS = """
@page { size: A4; margin: 14mm 13mm; }
body { font-family: 'Malgun Gothic', sans-serif; font-size: 10pt; line-height: 1.45; }
h1 { font-size: 15pt; border-bottom: 2px solid #000; padding-bottom: 4px; }
h2 { font-size: 12pt; background: #eee; padding: 3px 6px; margin-top: 16px; }
.item { break-inside: avoid; margin: 8px 0 12px; }
.q { margin: 0 0 4px; }
.tag { color: #555; font-size: 8.5pt; font-weight: normal; }
.sc { font-size: 9pt; }
pre { font-family: Consolas, 'D2Coding', monospace; font-size: 9pt; border: 1px solid #999; padding: 5px 8px; margin: 4px 0; white-space: pre-wrap; }
.box { border: 1px solid #666; padding: 5px 8px; margin: 4px 0; font-size: 9.5pt; }
.ch { display: flex; flex-wrap: wrap; gap: 2px 18px; margin-left: 6px; }
table { border-collapse: collapse; width: 100%; font-size: 8.8pt; }
td, th { border: 1px solid #888; padding: 3px 5px; vertical-align: top; }
th { background: #eee; }
.cols pre { white-space: pre; font-size: 8pt; overflow: hidden; }
.cols { column-count: 2; column-gap: 8mm; column-rule: 1px solid #bbb; }
.cover { border: 1px solid #000; padding: 6px 10px; margin-bottom: 8px; font-size: 9.5pt; }
"""


def html_doc(title, body):
    return f"<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>"


def to_pdf(html_path, pdf_path):
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", "file:///" + html_path.replace("\\", "/")],
                   capture_output=True, timeout=120)
    return os.path.exists(pdf_path)


def ans_rows_html(items, nums=None):
    rows = ["<table><tr><th>번호</th><th>정답</th><th>해설</th><th>근거 · 유형</th></tr>"]
    for k, it in enumerate(items):
        n = nums[k] if nums else it["id"]
        a = CIRCLED[it["ans"] - 1] if it["form"] == "선택" else html.escape(str(it["ans"]))
        rows.append(f"<tr><td>{n}</td><td>{a}</td><td>{html.escape(it['exp'])}</td><td>{html.escape(it['src'])}<br>{html.escape(it['tid'])} · {it['tier']}</td></tr>")
    rows.append("</table>")
    return "\n".join(rows)


def build_bank(units, header_md, stamp):
    items = all_items(units)
    rows = ["| 코드 | 단원 | 기본 | 표준 | 심화 | 최고 | 계 |", "|---|---|---|---|---|---|---|"]
    tot = [0] * 4
    for m in units:
        c = [sum(1 for it in m.ITEMS if it["tier"] == t) for t in TIERS]
        tot = [x + y for x, y in zip(tot, c)]
        rows.append(f"| {m.CODE} | {m.TITLE.split(' — ')[0]} | " + " | ".join(map(str, c)) + f" | {sum(c)} |")
    rows.append("| | **계** | " + " | ".join(f"**{x}**" for x in tot) + f" | **{sum(tot)}** |")
    md = [header_md.replace("{{TIER_TABLE}}", "\n".join(rows)), ""]
    for m in units:
        md += [f"## {m.CODE}. {m.TITLE}", "", f"> 근거: {m.BASIS}", ""]
        for t in TIERS:
            for it in m.ITEMS:
                if it["tier"] == t:
                    md.append(md_item(it))
    md += ["# 정답과 해설", "", "| ID | 난이도 | 정답 | 해설 | 근거 | 유형 |", "|---|---|---|---|---|---|"]
    for m in units:
        for t in TIERS:
            for it in m.ITEMS:
                if it["tier"] == t:
                    md.append(f"| {it['id']} | {it['tier']} | {ans_str(it)} | {it['exp'].replace('|', '∣')} | {it['src']} | {it['tid']} |")
    p = os.path.join(OUT, f"{stamp}_info_final_bank.md")
    open(p, "w", encoding="utf-8").write("\n".join(md) + "\n")
    # html/pdf
    qb, ab = [f"<h1>정보 기말고사 대비 문제은행 — 문제 ({len(items)}문항)</h1>"], [f"<h1>정보 기말고사 대비 문제은행 — 정답과 해설</h1>"]
    for m in units:
        qb.append(f"<h2>{m.CODE}. {html.escape(m.TITLE)}</h2>")
        ab.append(f"<h2>{m.CODE}. {html.escape(m.TITLE)}</h2>")
        ordered = [it for t in TIERS for it in m.ITEMS if it["tier"] == t]
        qb += [html_item(it) for it in ordered]
        ab.append(ans_rows_html(ordered))
    outs = []
    for name, body, title in (("문제", qb, "문제은행 문제"), ("정답해설", ab, "문제은행 정답해설")):
        hp = os.path.join(HERE, f"bank_{name}.html")
        open(hp, "w", encoding="utf-8").write(html_doc(title, "\n".join(body)))
        pp = os.path.join(OUT, f"정보_기말대비_문제은행_{len(items)}문항_{name}_{stamp}.pdf")
        outs.append((pp, to_pdf(hp, pp)))
    return p, outs


def main():
    units = load_units()
    ok = do_check(units)
    if sys.argv[1:] == ["check"]:
        sys.exit(0 if ok else 1)
    if not ok:
        print("검산 실패 — 빌드 중단")
        sys.exit(1)
    import sets
    stamp = "261128"
    hdr = open(os.path.join(HERE, "bank_header.md"), encoding="utf-8").read()
    p, outs = build_bank(units, hdr, stamp)
    print("bank:", p, outs)
    for r in sets.build(units, all_items(units), stamp, md_item, html_item, ans_rows_html, ans_str, html_doc, to_pdf, OUT, HERE):
        print("set:", r)


if __name__ == "__main__":
    main()
