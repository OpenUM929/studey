"""풀이용 HTML 문제은행 생성: 기존 261127 은행(368, md 파싱) + 신규 261128 은행(263, units 원본).
선택형은 고르면 바로 정오·해설, 단답형은 '정답 보기'로 정답·해설 공개. 풀이 기록은 브라우저 localStorage.
사용: python quiz.py  → ../정보_기말대비_문제은행_풀이_<N>문항_261128.html"""
import os, re, json, sys
import build

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
OLD_MD = r"C:\dev\study\temp\261127_05_info_final_bank_368.md"
CIRC = "①②③④⑤"
OLD_N = 368


def parse_old(path):
    lines = open(path, encoding="utf-8-sig").read().replace("\r\n", "\n").split("\n")
    a = lines.index("# 정답과 해설")
    body, tail = lines[:a], lines[a:]
    ans = {}
    for l in tail:
        m = re.match(r"\| ([A-P]-\d+) \| (\S+) \| ([^|]+) \| `([^`]*)` \| (.*) \| (.*) \|$", l)
        if m:
            ans[m.group(1)] = dict(tier=m.group(2), exp=m.group(5).strip(), src=m.group(6).strip(), ans=m.group(4))
    items, unit, unit_title, cur, fence = [], None, None, None, None
    for l in body:
        if fence is None and l.startswith("## "):
            m = re.match(r"## ([A-P])\. (.*)", l)
            unit, unit_title = m.group(1), m.group(2)
            continue
        m = re.match(r"\*\*([A-P]-\d+)\*\* \[(\S+) · ([^\]]+)\] (.*)", l) if fence is None else None
        if m:
            cur = dict(id=m.group(1), tier=m.group(2), kind=m.group(3), q=m.group(4).strip(), blocks=[], ch=[],
                       unit="O" + unit, unit_title=unit_title, bank="261127")
            items.append(cur)
            continue
        if cur is None:
            continue
        if l.startswith("```"):
            if fence is None:
                fence = []
            else:
                cur["blocks"].append(("code", "\n".join(fence))); fence = None
            continue
        if fence is not None:
            fence.append(l); continue
        s = l.rstrip()
        if not s:
            continue
        if s[0] in CIRC:
            cur["ch"].append(s[1:].strip()); continue
        if s.startswith("> "):
            cur["blocks"].append(("box", s[2:])); continue
        cur["blocks"].append(("text", s))
    out = []
    for it in items:
        a = ans[it["id"]]
        sel = it["kind"].startswith("선택")
        if sel:
            assert len(it["ch"]) == 5 and a["ans"] in CIRC, (it["id"], it["ch"], a["ans"])
            av = CIRC.index(a["ans"]) + 1
        else:
            assert not it["ch"], it["id"]
            av = a["ans"]
        assert a["tier"] == it["tier"], it["id"]
        out.append(dict(id=it["id"], bank="261127", unit=it["unit"], tier=it["tier"], form="선택" if sel else "단답",
                        kind=it["kind"], q=it["q"], blocks=merge(it["blocks"]), ch=it["ch"], ans=av,
                        exp=a["exp"], src=a["src"]))
    units = []
    for it in out:
        if not units or units[-1]["code"] != it["unit"]:
            units.append(dict(code=it["unit"], bank="261127", title=next(x["unit_title"] for x in items if x["unit"] == it["unit"])))
    return out, units


def merge(blocks):
    res = []
    for k, v in blocks:
        if res and res[-1][0] == k and k in ("box", "text"):
            res[-1] = (k, res[-1][1] + "\n" + v)
        else:
            res.append((k, v))
    return [list(b) for b in res]


def new_items():
    units = build.load_units()
    out, us = [], []
    for m in units:
        us.append(dict(code=m.CODE, bank="261128", title=m.TITLE))
        for t in build.TIERS:
            for it in m.ITEMS:
                if it["tier"] != t:
                    continue
                blocks = []
                if it.get("box"): blocks.append(["box", it["box"].strip("\n")])
                if it.get("code"): blocks.append(["code", it["code"].strip("\n")])
                out.append(dict(id=it["id"], bank="261128", unit=m.CODE, tier=it["tier"], form=it["form"], kind=it["form"] + "형",
                                q=it["q"], blocks=blocks, ch=list(it.get("ch") or []), ans=it["ans"], exp=it["exp"],
                                src=it["src"] + (" · " + it["tid"] if it.get("tid") else "")))
    return out, us


def main():
    old, ou = parse_old(OLD_MD)
    new, nu = new_items()
    assert len(old) == OLD_N, len(old)
    ids = [i["bank"] + ":" + i["id"] for i in old + new]
    assert len(ids) == len(set(ids))
    data = dict(items=new + old, units=nu + ou)
    tpl = open(os.path.join(HERE, "quiz_template.html"), encoding="utf-8").read()
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    n = len(old) + len(new)
    page = tpl.replace("__DATA__", js).replace("__N__", str(n)).replace("__NEW__", str(len(new))).replace("__OLD__", str(len(old)))
    p = os.path.join(OUT, f"정보_기말대비_문제은행_풀이_{n}문항_261128.html")
    open(p, "w", encoding="utf-8").write(page)
    print("old", len(old), "new", len(new), "total", n, "->", p)


if __name__ == "__main__":
    main()
