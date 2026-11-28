"""기말 대비 3세트 편성·검사·출력. 문항은 문제은행에서 뽑는다(세트 간 중복 금지)."""
import os, html

SEL_SC = [4.1, 3.4, 4.2, 4.1, 3.7, 3.3, 3.8, 3.2, 3.7, 4.4, 3.6, 4, 4.3, 4.1, 3.4, 4.2, 4.2, 4.3]  # 2025 기말 선택형 번호별 배점
SHORT_SC = [4, 4, 4, 4, 4, 5, 5]  # 2025 기말 단답형 배점

SETS = [
    dict(no=1, title='세트 1 — 표준형(2025 기말 형식, 교과서 14단원을 고르게 담음)',
         sel=['CM-05', 'TR-04', 'VA-01', 'VA-02', 'LI-03', 'BF-04', 'FN-01', 'SU-10', 'MO-08', 'SO-17', 'VA-08', 'IF-07', 'LI-05', 'DI-07', 'DI-04', 'FN-09', 'FN-11', 'SE-18'],
         short=['TR-08', 'SU-03', 'SE-08', 'NW-20', 'BF-12', 'SU-19', 'LP-15']),
    dict(no=2, title='세트 2 — 심화형(심화·최고 비중 확대)',
         sel=['NW-02', 'TR-07', 'SU-05', 'SO-05', 'CM-25', 'SE-10', 'IF-09', 'LP-09', 'LI-06', 'BF-10', 'DI-05', 'DI-06', 'TR-17', 'SO-20', 'VA-13', 'LP-12', 'FN-07', 'MO-12'],
         short=['NW-15', 'SO-23', 'SE-16', 'CM-22', 'IF-13', 'LI-16', 'FN-14']),
    dict(no=3, title='세트 3 — 고난도형(2025 기말·학습지 Quiz 14 이상 문항 중심)',
         sel=['IF-08', 'LP-05', 'LI-11', 'LI-07', 'FN-04', 'CM-19', 'SU-14', 'SU-17', 'SO-22', 'SO-26', 'VA-16', 'VA-14', 'LP-16', 'LI-12', 'DI-11', 'DI-12', 'NW-19', 'TR-23'],
         short=['MO-13', 'CM-21', 'TR-19', 'SU-22', 'SE-20', 'BF-14', 'FN-13']),
]

COVER = ("2026학년도 2학기 정보 기말고사 대비 · 2025 기출 형식(선택형은 '가장 적절한 것은?' 단일 선택, 합답형 없음) · 선택형 18문항(70점) + 단답형 7문항(30점) = 100점 · "
         "번호별 배점은 2025학년도 2학기 기말고사와 같음 · 정렬·탐색 횟수 문항은 문항마다 세는 기준을 밝힘")


def check(byid):
    errs, used = [], {}
    for s in SETS:
        if len(s["sel"]) != 18 or len(s["short"]) != 7:
            errs.append(f"세트{s['no']} 문항 수 {len(s['sel'])}+{len(s['short'])}")
        for i in s["sel"]:
            if i not in byid: errs.append(f"세트{s['no']} 없는 ID {i}")
            elif byid[i]["form"] != "선택": errs.append(f"세트{s['no']} {i} 선택형 자리에 단답형")
        for i in s["short"]:
            if i not in byid: errs.append(f"세트{s['no']} 없는 ID {i}")
            elif byid[i]["form"] != "단답": errs.append(f"세트{s['no']} {i} 단답형 자리에 선택형")
        for i in s["sel"] + s["short"]:
            if i in used: errs.append(f"{i} 중복(세트{used[i]}·세트{s['no']})")
            used[i] = s["no"]
    if round(sum(SEL_SC), 1) != 70 or sum(SHORT_SC) != 30:
        errs.append("배점 합계 오류")
    return errs


def build(units, items, stamp, md_item, html_item, ans_rows_html, ans_str, html_doc, to_pdf, OUT, HERE):
    byid = {it["id"]: it for it in items}
    errs = check(byid)
    if errs:
        raise SystemExit("세트 검사 실패: " + "; ".join(errs))
    res = []
    md = ["---", "title: 정보 기말고사 대비 3세트", "subject: info", "target_exam: 2026-2F", f"date: 20{stamp[:2]}-{stamp[2:4]}-{stamp[4:]}",
          "intended_use: practice", "scope_confirmed: true  # 선생님 공지 범위 + 교과서 스캔(사용자 확정 261128)",
          "form: 선택 18(70점) + 단답 7(30점), 번호별 배점 = 2025 기말", "source_bank: 261128_info_final_bank.md", "---", ""]
    ans_body = ["<h1>정보 기말고사 대비 3세트 — 정답과 해설</h1>"]
    for s in SETS:
        sel = [byid[i] for i in s["sel"]]; sh = [byid[i] for i in s["short"]]
        tiers = {t: sum(1 for it in sel + sh if it["tier"] == t) for t in ("기본", "표준", "심화", "최고")}
        tline = " · ".join(f"{t} {n}" for t, n in tiers.items())
        md += [f"# {s['title']}", "", f"> 난이도 구성: {tline}", "", "## 선택형 문항", ""]
        for k, it in enumerate(sel):
            md.append(md_item(it, num=k + 1, score=SEL_SC[k]))
        md += ["## 단답형 문항", "", "OMR 카드 뒷면에 볼펜으로 답을 작성하시오.", ""]
        for k, it in enumerate(sh):
            md.append(md_item(it, num=f"[단답형{k + 1}]", score=SHORT_SC[k]))
        md += ["## 정답과 해설", "", "| 번호 | 정답 | 배점 | 출처(은행 ID) | 난이도 | 해설 |", "|---|---|---|---|---|---|"]
        for k, it in enumerate(sel):
            md.append(f"| {k + 1} | {ans_str(it)} | {SEL_SC[k]} | {it['id']} | {it['tier']} | {it['exp'].replace('|', '∣')} |")
        for k, it in enumerate(sh):
            md.append(f"| 단답{k + 1} | {ans_str(it)} | {SHORT_SC[k]} | {it['id']} | {it['tier']} | {it['exp'].replace('|', '∣')} |")
        md.append("")
        # 문제지 PDF
        body = [f"<div class='cover'><b>정보 기말고사 대비 {html.escape(s['title'])}</b><br>{html.escape(COVER)}<br>학번: ______ 이름: __________</div>",
                "<h2>선택형 문항</h2><div class='cols'>"]
        body += [html_item(it, num=k + 1, score=SEL_SC[k]) for k, it in enumerate(sel)]
        body += ["</div><h2>단답형 문항</h2><p>OMR 카드 뒷면에 볼펜으로 답을 작성하시오.</p><div class='cols'>"]
        body += [html_item(it, num=f"[단답형{k + 1}]", score=SHORT_SC[k]) for k, it in enumerate(sh)]
        body.append("</div>")
        hp = os.path.join(HERE, f"set{s['no']}_문제지.html")
        open(hp, "w", encoding="utf-8").write(html_doc(f"정보 기말고사 대비 세트 {s['no']}", "\n".join(body)))
        pp = os.path.join(OUT, f"정보_기말대비_세트{s['no']}_문제지_{stamp}.pdf")
        res.append((pp, to_pdf(hp, pp)))
        nums = [str(k + 1) for k in range(18)] + [f"단답{k + 1}" for k in range(7)]
        ans_body += [f"<h2>{html.escape(s['title'])}</h2><p>난이도 구성: {tline}</p>", ans_rows_html(sel + sh, nums)]
    p = os.path.join(OUT, f"{stamp}_info_final_sets_3.md")
    open(p, "w", encoding="utf-8").write("\n".join(md) + "\n")
    res.append((p, True))
    hp = os.path.join(HERE, "sets_정답해설.html")
    open(hp, "w", encoding="utf-8").write(html_doc("정보 기말고사 대비 3세트 정답과 해설", "\n".join(ans_body)))
    pp = os.path.join(OUT, f"정보_기말대비_3세트_정답해설_{stamp}.pdf")
    res.append((pp, to_pdf(hp, pp)))
    return res
