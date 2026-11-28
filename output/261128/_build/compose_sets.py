"""기말 대비 3세트 자동 편성(결과 ID는 sets.py에 고정 기록한다).
사용자 결정 261128: 세트는 2025 기출 형식만 — 선택형은 '가장 적절한 것은?' 단일 선택(합답형 제외), 단답형은 '쓰시오'.
조건: 세트당 선택 18 + 단답 7, 14단원 모두 포함, 단원당 최대 3문항, 선택형 정답 위치 ①~⑤ 각 3~4개,
세트 간 중복 0, 누설 짝 동시 수록 금지. 형식·난이도별 할당량(QUOTA)으로 세트 성격을 정한다."""
import random, collections
import build

LEAK = [("SE-08", "SE-17"), ("DI-10", "DI-15"), ("SO-08", "SO-28"), ("NW-05", "NW-19"), ("NW-05", "NW-20"), ("NW-13", "NW-16"),
        ("NW-13", "NW-20"), ("NW-13", "NW-19"), ("MO-03", "MO-10"), ("MO-03", "MO-13"), ("MO-06", "MO-12"), ("MO-09", "MO-12"),
        ("BF-12", "BF-15"), ("DI-05", "DI-13"), ("SO-24", "SO-25"), ("SE-12", "SE-14"), ("IF-03", "IF-04"), ("TR-15", "TR-20"),
        ("SU-15", "SU-19"), ("CM-08", "CM-24"), ("NW-10", "NW-19"), ("SU-11", "SU-21"), ("MO-12", "MO-13"), ("NW-19", "NW-20"), ("NW-10", "NW-20"), ("SO-24", "SO-14"), ("TR-08", "TR-19")]
UNITS = build.UNIT_ORDER
QUOTA = {
    1: {"선택": {"기본": 7, "표준": 8, "심화": 2, "최고": 1}, "단답": {"표준": 3, "심화": 2, "최고": 2}},
    2: {"선택": {"기본": 4, "표준": 8, "심화": 5, "최고": 1}, "단답": {"표준": 1, "심화": 2, "최고": 4}},
    3: {"선택": {"기본": 0, "표준": 5, "심화": 11, "최고": 2}, "단답": {"심화": 1, "최고": 6}},
}
ORDER = {"기본": 0, "표준": 1, "심화": 2, "최고": 3}


def eligible(it):
    if it["form"] == "선택":
        return (it["q"].split(" (단,")[0].rstrip().endswith("가장 적절한 것은?")
                and not (it.get("box") or "").lstrip().startswith("ㄱ.") and "ㄱ, ㄴ" not in it["ch"][0])
    return "쓰시오" in it["q"]


def try_set(rnd, pool, used, quota):
    slots = [(f, t) for f, d in quota.items() for t, n in d.items() for _ in range(n)]
    rnd.shuffle(slots)
    pick, cnt = [], collections.Counter()
    for f, t in slots:
        cand = [it for it in pool if it["id"] not in used and it not in pick and it["form"] == f and it["tier"] == t and cnt[it["_unit"]] < 3]
        missing = [u for u in UNITS if cnt[u] == 0]
        pref = [it for it in cand if it["_unit"] in missing]
        cand = pref or cand
        if not cand:
            return None
        it = rnd.choice(cand); pick.append(it); cnt[it["_unit"]] += 1
    ids = {i["id"] for i in pick}
    if set(cnt) != set(UNITS) or any(a in ids and b in ids for a, b in LEAK):
        return None
    sel = [i for i in pick if i["form"] == "선택"]
    c = collections.Counter(i["ans"] for i in sel)
    if any(not (3 <= c.get(p, 0) <= 4) for p in range(1, 6)):
        return None
    sel.sort(key=lambda i: (ORDER[i["tier"]], UNITS.index(i["_unit"])))
    sh = sorted([i for i in pick if i["form"] == "단답"], key=lambda i: (ORDER[i["tier"]], UNITS.index(i["_unit"])))
    return [i["id"] for i in sel], [i["id"] for i in sh]


def compose(seed, tries=20000):
    rnd = random.Random(seed)
    pool = [it for it in build.all_items(build.load_units()) if eligible(it)]
    used, result = set(), {}
    for no in (3, 2, 1):
        for _ in range(tries):
            r = try_set(rnd, pool, used, QUOTA[no])
            if r:
                result[no] = r; used |= set(r[0]) | set(r[1]); break
        else:
            return None
    return result


if __name__ == "__main__":
    for seed in range(50):
        r = compose(seed)
        if r:
            print("seed", seed)
            for no in (1, 2, 3):
                print(no, r[no])
            break
    else:
        print("편성 실패")
