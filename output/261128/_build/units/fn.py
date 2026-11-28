from helper import C

CODE = "FN"
TITLE = "함수 — 정의·호출·반환값·지역/전역 변수·재귀 함수"
BASIS = "2025 기말 선택 1·8·10·13·14·17, 단답 2·4·6 · 학습지① p.03–10(함수, 지역/전역, 재귀 4종, Quiz 1~14)"

ITEMS = [
    C("FN-01", "기본", "def area(w, h):\n    return w * h // 2\nprint(area(6, 4) + area(5, 3))", ['19', '19.5', '20', '12', '27'], 1, "area(6, 4) = 24 // 2 = 12, area(5, 3) = 15 // 2 = 7(몫) → 19. /를 썼다면 19.5.", "학습지① p.03 triangle(w, h) 구조 변형", "IN-19·IN-01"),
    C("FN-02", "기본", "def f(x):\n    return x * 2 + 1\nprint(f(f(2)))", ['11', '5', '9', '13', '10'], 1, "안쪽부터: f(2) = 5, 그 값을 다시 넣어 f(5) = 11.", "학습지① p.03 f(x) = 2x + 1 구조 변형(합성 호출)", "IN-19"),
    C("FN-03", "기본", "def hello():\n    print('hi', end=' ')\nfor i in range(3):\n    hello()", ["hi hi hi", "hi", "hi hi", "hihihi", "3"], 1,
      "함수를 3번 호출한다.", "학습지① p.04", "IN-19"),
    C("FN-04", "표준", "def show(n):\n    print(n, end=' ')\n    return n * 2\nx = show(3) + show(4)\nprint(x)", ['3 4 14', '14', '3 4 7', '6 8 14', '3 4'], 1, "show(3)이 3을 출력하고 6을, show(4)가 4를 출력하고 8을 돌려준다. 출력(print)과 반환(return)은 다르다 → 3 4 다음에 14.", "학습지① p.03 · 2025 기말 선택 1 구조 변형", "IN-19"),
    C("FN-05", "표준", "x = 7\ndef func(x):\n    x = x + 3\n    return x\nx = func(x) * 2\nprint(x)", ['20', '14', '10', '17', '7'], 1, "함수 안의 x는 매개변수(지역변수)라 바깥 x를 직접 바꾸지 않는다. 하지만 돌려받은 10에 2를 곱해 바깥에서 x에 다시 대입하므로 x = 20.", "2025 기말 선택 10 · 학습지① p.05 구조 변형(반환값 재대입)", "IN-20"),
    C("FN-06", "표준", "score = 10\ndef add(n):\n    global score\n    score += n\n    return score\ndef reset():\n    score = 0\nadd(5)\nreset()\nprint(add(1))", ['16', '1', '6', '15', '11'], 1, "add(5)로 전역 score = 15. reset() 안의 score는 global이 없어 지역변수라 전역 값은 그대로 15. add(1) → 16.", "2025 기말 선택 14 · 학습지① p.05 구조 변형(global 유무 비교)", "IN-20"),
    C("FN-07", "심화", "def abc(n):\n    if n == 1:\n        return 1\n    if n % 2 == 0:\n        return abc(n // 2) + 1\n    return abc(n - 1) * 2\nprint(abc(6))", ['5', '4', '8', '6', '3'], 1, "abc(6) = abc(3) + 1, abc(3) = abc(2) × 2, abc(2) = abc(1) + 1 = 2 → abc(3) = 4 → abc(6) = 5.", "2025 기말 선택 8(홀짝 분기 재귀)·단답 2 구조 변형", "IN-21"),
    C("FN-08", "표준", "def count(n):\n    if n == 0:\n        return 0\n    return count(n // 10) + 1\nprint(count(4096))", ['4', '3', '5', '19', '0'], 1, "4096 → 409 → 40 → 4 → 0에서 멈추고 돌아오며 1씩 더한다 → 자릿수 4.", "학습지① 재귀 2(종료 조건) · 2025 중간 선택 18", "IN-21"),
    C("FN-09", "심화", "def g(n):\n    if n < 10:\n        return n\n    s = 0\n    while n > 0:\n        s += n % 10\n        n //= 10\n    return g(s)\nprint(g(98765))", ['8', '35', '5', '9', '98765'], 1, "각 자리 합 9+8+7+6+5 = 35, 아직 10 이상이라 다시 3+5 = 8. 한 자리가 될 때까지 되풀이한다.", "학습지① 재귀 + 2025 중간 선택 18(while) 결합", "IN-21·IN-08"),
    C("FN-10", "심화", "def f(x):\n    s = 0\n    for n in x:\n        if n % 3 == 0:\n            s += n\n    return s\ndef g(x):\n    return f(x) * 2 - len(x)\nprint(g([3, 4, 6, 9, 10]))", ["31", "36", "18", "26", "41"], 1,
      "f = 3 + 6 + 9 = 18 → 18 × 2 − 5 = 31.", "학습지① Quiz 9", "IN-19"),
        C("FN-11", "심화", "def rev(s):\n    if len(s) == 0:\n        return \"\"\n    if s[0] in \"AEIOU\":\n        return rev(s[1:])\n    return rev(s[1:]) + s[0]\nprint(rev(\"CODE\"))", ['DC', 'EDOC', 'CD', 'ED', 'DCEO'], 1, "rev('CODE') = rev('ODE') + 'C', O는 모음이라 rev('DE'), = rev('E') + 'D', E도 모음이라 rev('') = '' → 'D' + 'C' = 'DC'. 모음을 건너뛰며 자음만 거꾸로 붙인다.", "학습지① Quiz 12 구조 변형(조건 분기 추가)", "IN-21·IN-04"),
    C("FN-12", "최고", "v = 1\ndef calc(n):\n    global v\n    if n % 2 == 0:\n        v = v + n\n    else:\n        v = v * n\n    return v\ntotal = 0\nfor k in range(1, 5):\n    total += calc(k)\nprint(total, v)", ans="26 13", exp="k=1(홀수): v = 1 × 1 = 1, total 1 / k=2(짝수): v = 1 + 2 = 3, total 4 / k=3: v = 3 × 3 = 9, total 13 / k=4: v = 9 + 4 = 13, total 26. 전역 v가 호출마다 이어진다.", src="2025 기말 선택 17 구조 변형(반복 + 분기 + 전역 변수)", tid="IN-20·IN-06"),
    C("FN-13", "최고", "def func(n):\n    if n <= 0:\n        return\n    print(n, end='')\n    func(n - 2)\n    func(n - 3)\nfunc(5)", ans="5312", exp="func(5): 5 출력 → func(3): 3 출력 → func(1): 1 출력 → func(-1)·func(-2) 종료 → func(3)으로 돌아와 func(0) 종료 → func(5)로 돌아와 func(2): 2 출력 → func(0)·func(-1) 종료. 결과 5312.", src="학습지① Quiz 11 구조 변형(두 갈래 호출)", tid="IN-21"),
    C("FN-14", "최고", 'count = 0\ndef f(n):\n    global count\n    count += 1\n    if n <= 1:\n        return n\n    if n % 2 == 0:\n        return f(n // 2) + f(n - 1)\n    return f(n - 2) * 2\nprint(f(8), count)', ans="12 11",
      exp="홀수는 한 갈래, 짝수는 두 갈래로 호출한다. f(1)=1, f(2)=f(1)+f(1)=2(호출 3), f(3)=f(1)×2=2(호출 2), f(4)=f(2)+f(3)=4(호출 6), f(5)=f(3)×2=4(호출 3), f(7)=f(5)×2=8(호출 4), f(8)=f(4)+f(7)=12, 호출 수 1+6+4 = 11.", src="2025 기말 선택 8(홀짝 분기 재귀)·단답 4 · 학습지① 재귀 · 전역 변수", tid="IN-21·IN-20"),
    C("FN-15", "심화", "def list_sum(lst):\n    if len(lst) == 0:\n        return 0\n    if lst[0] % 2 == 1:\n        return lst[0] + list_sum(lst[1:])\n    return list_sum(lst[1:]) - lst[0]\nprint(list_sum([3, 4, 5, 6]))", ans="-2",
      exp="뒤에서부터: [] → 0, [6] → 0 − 6 = −6, [5,6] → 5 + (−6) = −1, [4,5,6] → −1 − 4 = −5, [3,…] → 3 + (−5) = −2. 홀수는 더하고 짝수는 뺀다.", src="학습지① 재귀 4(list_sum)", tid="IN-21"),
        C("FN-16", "최고", "def count_up(n):\n    acc = []\n    def helper(k):\n        if k > n:\n            return len(acc)\n        if k % 3 != 0:\n            acc.append(k)\n        return helper(k + 2)\n    return helper(1)\nr = count_up(8)\nprint(r)", ans="3", exp="helper가 k = 1, 3, 5, 7, 9로 2씩 늘며 자기 자신을 호출하고(깊이 5), 3의 배수가 아닌 1, 5, 7만 acc에 담는다. k = 9 > 8에서 len(acc) = 3을 돌려준다. 3의 배수를 담는 것으로 거꾸로 읽으면 1(3).", src="학습지① Quiz 14(고난이도) 구조 변형(반환값·간격·조건)", tid="IN-21"),
]
