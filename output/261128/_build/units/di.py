from helper import C

CODE = "DI"
TITLE = "딕셔너리 — 생성·조회·추가·수정·삭제·keys/values/items·in·update·pop"
BASIS = "2025 기말 선택 11·15, 단답 1·3 · 학습 사이트 '딕셔너리 퀴즈'(키와 값, 조회, 순서 유지·위치 번호 조회 불가, keys·values·items, in은 키 확인, 추가·수정, update, pop(키))"
T = "딕셔너리(카탈로그 미등재 — 2025 기말 근거)"

ITEMS = [
    C("DI-01", "기본", "score = {'하준': 90, '서연': 85}\nscore['하준'] = score['서연'] + 10\nprint(score['하준'] - score['서연'], len(score))", ['10 2', '5 2', '10 3', '95 2', '0 2'], 1, "기존 키 '하준'에 대입하면 값이 95로 바뀐다(항목 수는 그대로 2). 95 − 85 = 10.", "2025 기말 선택 11 구조 변형(조회 + 수정)", T),
    C("DI-02", "기본", "d = {}\nd['a'] = 1\nd['b'] = d['a'] + 1\nd['a'] = d['b'] * 3\nprint(d)", ["{'a': 6, 'b': 2}", "{'a': 1, 'b': 2}", "{'a': 3, 'b': 2}", "{'a': 6, 'b': 6}", "{'b': 2, 'a': 6}"], 1, "a = 1 추가, b = 2 추가, a를 2 × 3 = 6으로 수정. 수정해도 키의 순서(a, b)는 처음 추가한 순서 그대로다.", "사이트 딕셔너리(추가·수정·순서 유지)", T),
    C("DI-03", "기본", "d = {'x': 1, 'y': 2}\nprint('x' in d, 2 in d.values(), 'z' in d.keys())", ['True True False', 'True False False', 'False True False', 'True True True', 'x 2 z'], 1, "in d는 키를, in d.values()는 값을 확인한다. 'z'는 키에 없다.", "사이트 딕셔너리(in·keys·values)", T),
    C("DI-04", "표준", "d = {'kor': 4, 'eng': 9, 'sci': 6}\nbest = ''\nfor k, v in d.items():\n    if v > 5:\n        best += k[0]\nprint(len(d) * min(d.values()), best)", ['12 es', '18 es', '12 ks', '12 eng', '27 es'], 1, "항목 3개 × 가장 작은 값 4 = 12. items()로 (키, 값)을 꺼내 값이 5보다 큰 eng, sci의 첫 글자만 이어 붙인다 → es.", "2025 기말 선택 15 구조 변형(items 순회·문자열 누적) · 생각상자 len·min", T),
    C("DI-05", "표준", "d = {'a': 1, 'b': 2}\nd.update({'b': 20, 'c': 30})\nprint(d)", ["{'a': 1, 'b': 20, 'c': 30}", "{'a': 1, 'b': 2, 'c': 30}", "{'a': 1, 'b': 2, 'b': 20, 'c': 30}", "{'b': 20, 'c': 30}", "{'a': 1, 'b': 22, 'c': 30}"], 1,
      "update는 있는 키(b)는 수정, 없는 키(c)는 추가한다.", "2025 기말 단답 3 · 사이트(update)", T),
    C("DI-06", "표준", "d = {'pen': 3, 'cup': 5, 'bag': 1}\nx = d.pop('cup') + d.pop('bag')\nd['sum'] = x\nprint(d)", ["{'pen': 3, 'sum': 6}", "{'pen': 3, 'cup': 5, 'bag': 1, 'sum': 6}", "{'pen': 3, 'sum': 'cupbag'}", "{'sum': 6, 'pen': 3}", "{'pen': 3}"], 1, "pop(키)는 항목을 지우며 값을 돌려준다: 5 + 1 = 6. 남은 pen 뒤에 sum이 추가된다.", "2025 기말 단답 3 · 사이트(pop)", T),
    C("DI-07", "표준", "d = {'kor': 80, 'eng': 95, 'math': 70}\ntotal = 0\nfor k, v in d.items():\n    if v >= 80:\n        total += v\nprint(total)", ["175", "245", "95", "80", "165"], 1,
      "items()는 (키, 값) 쌍. 80 이상인 80 + 95.", "사이트(items)", T),
    C("DI-08", "표준", "d = {3: 'c', 1: 'a', 2: 'b'}\nprint(list(d.keys()), d[1])", ["[3, 1, 2] a", "[1, 2, 3] a", "[3, 1, 2] c", "['c', 'a', 'b'] a", "[3, 1, 2] 'a'"], 1,
      "딕셔너리는 추가한 순서를 유지하지만, d[1]은 '1번째 위치'가 아니라 '키 1'의 값.", "사이트(순서 유지·위치 번호로 찾지 않음)", T),
    C("DI-09", "표준", "d = {'x': 1}\nkey = 'y'\nif key in d:\n    print(d[key])\nelse:\n    d[key] = 0\n    print(d)", ["{'x': 1, 'y': 0}", '오류 발생', '1', "{'x': 1}", "{'y': 0}"], 1, "'y'는 키에 없으므로 조회하지 않고 else에서 0으로 추가한다. in으로 먼저 확인하면 없는 키를 조회하는 오류를 피할 수 있다.", "사이트 딕셔너리(in으로 키 확인·추가)", T),
    C("DI-10", "심화", 'd = {}\nfor ch in "banana":\n    if ch in d:\n        d[ch] += 1\n    else:\n        d[ch] = 1\nprint(d)', ans="{'b': 1, 'a': 3, 'n': 2}",
      exp="처음 나온 글자는 1로 추가, 다시 나오면 1 증가. 처음 나온 순서(b, a, n)를 유지한다.", src="사이트(추가·수정·in) · 2025 기말 단답 1", tid=T),
    C("DI-11", "심화", "stock = {'apple': 5, 'pear': 0, 'kiwi': 7}\nfor k in list(stock.keys()):\n    if stock[k] == 0:\n        stock.pop(k)\nstock['kiwi'] -= 2\nprint(stock, sum(stock.values()))", ["{'apple': 5, 'kiwi': 5} 10", "{'apple': 5, 'pear': 0, 'kiwi': 5} 10", "{'apple': 5, 'kiwi': 7} 12", "{'apple': 5, 'kiwi': 5} 12", "{'kiwi': 5} 5"], 1,
      "값이 0인 pear를 지우고 kiwi는 5로 수정 → 5 + 5 = 10.", "사이트(pop·수정·values)", T),
        C("DI-12", "심화", "d = {'a': [1, 2], 'b': [3]}\nd['b'].append(4)\nd['c'] = []\nfor x in d['a']:\n    d['c'].append(x)\nfor x in d['b']:\n    d['c'].append(x * 10)\nprint(len(d['c']), d['c'][-1])", ['4 40', '4 4', '3 40', '4 30', '2 40'], 1, "값으로 리스트를 가질 수 있다. d['b'] = [3, 4], d['c']에는 1, 2와 30, 40이 차례로 들어가 [1, 2, 30, 40] → 길이 4, 마지막 40.", "사이트 딕셔너리(키와 값) · 생각상자 append · 2025 중간 단답 4(음수 인덱스)", "딕셔너리(카탈로그 미등재 — 2025 기말 근거)"),
        C("DI-13", "최고", "a = {1: 2, 2: 3, 3: 4, 'k': 5}\nb = {3: 10, 4: 1}\na.update(b)\nc = a.pop(2) * 2\ntotal = 0\nfor k, v in a.items():\n    if v % 2 == 0:\n        total += v\nprint(total + c, len(a))", ans="18 4", exp="update 후 {1: 2, 2: 3, 3: 10, 'k': 5, 4: 1}(키 3은 10으로 덮어씀). pop(2) → 3, c = 6, 남은 항목 4개. 짝수 값 2 + 10 = 12 → 12 + 6 = 18.", src="2025 기말 단답 3 구조 변형(items 순회·조건 누적)", tid="딕셔너리(카탈로그 미등재 — 2025 기말 근거)"),
    C("DI-14", "심화", "table = {'A': 'Z', 'B': 'X', 'C': 'U', 'D': 'M', 'E': 'T'}\nplain = 'BAD CODE'\nresult = ''\nfor ch in plain:\n    if ch in table:\n        result += table[ch]\n    else:\n        result += ch\nprint(result)", ans="XZM UOMT",
      exp="교과서 단일 치환 암호 표를 딕셔너리로 만든 것. 표에 없는 O와 공백은 그대로 둔다: B→X, A→Z, D→M, ' ', C→U, O, D→M, E→T.", src="교과 p.62 단일 치환 암호 표 · 사이트(in)", tid=T + " + 교과Ⅱ-1"),
    C("DI-15", "최고", "votes = ['kim', 'lee', 'kim', 'park', 'lee', 'kim', 'park', 'lee']\nd = {}\nfor v in votes:\n    if v in d:\n        d[v] += 1\n    else:\n        d[v] = 1\nbest = ''\nfor k, v in d.items():\n    if best == '' or v > d[best]:\n        best = k\nprint(best, d[best])", ans="kim 3",
      exp="kim 3, lee 3, park 2. v > d[best]는 '더 클 때만' 바꾸므로 동점인 lee는 먼저 나온 kim을 이기지 못한다.", src="사이트(items·in·추가·수정)", tid=T),
]
