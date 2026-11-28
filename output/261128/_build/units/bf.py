from helper import C

CODE = "BF"
TITLE = "내장 함수·메서드 16종 — len·index·count·sorted·sort·set·abs·divmod·enumerate·reversed·sum·max·min·append·pop·in"
BASIS = "학습 사이트 '생각상자'(16종 + pop(i)·sort(reverse=True)·reverse()) · 2025 중간 선택 5·14 · 2025 기말 선택 5"
T = "IN-12·IN-13"

ITEMS = [
    C("BF-01", "표준", 'a = [3, 1, 2]\nprint(sorted(a)[0], a.sort(), a[0])', ["1 None 1", "1 None 3", "1 [1, 2, 3] 1", "3 None 1", "1 1 1"], 1,
      "sorted(a)는 새 리스트라 [0]은 1(원본은 아직 그대로). a.sort()는 None을 돌려주며 원본을 정렬 → 그 뒤 a[0]은 1. 왼쪽부터 차례로 계산된다.", "사이트 생각상자 4·5", T, q="파이썬 코드의 출력 결과로 가장 적절한 것은? (단, sort()는 원본 리스트를 정렬하고 결과 값으로 None을 돌려준다.)"),
    C("BF-02", "기본", "print(divmod(17, 5))", ["(3, 2)", "(2, 3)", "3.4", "(3, 2.0)", "3 2"], 1,
      "(몫, 나머지) 튜플.", "사이트 생각상자 8", T),
    C("BF-03", "기본", "a = [5, 7, 5, 9, 7]\nprint(a.index(max(a)), a.count(min(a)))", ['3 2', '9 5', '2 3', '3 1', '4 2'], 1, "max(a) = 9는 인덱스 3, min(a) = 5는 2개. 값이 아니라 위치와 개수를 묻는다.", "사이트 생각상자 2·3·12·13", T),
    C("BF-04", "기본", "print(len(set([3, 1, 3, 2, 1])))", ["3", "5", "2", "6", "1"], 1,
      "set은 중복을 없앤다: {1, 2, 3}.", "사이트 생각상자 6", T),
    C("BF-05", "기본", "a = ['a', 'b', 'c']\nprint('b' in a, 3 in [1, 2])", ["True False", "False True", "True True", "1 False", "b False"], 1,
      "in은 포함 여부를 True/False로 돌려준다.", "사이트 생각상자 16", T),
    C("BF-06", "표준", "for i, x in enumerate(reversed([5, 7, 9])):\n    print(i * x, end=' ')", ['0 7 10', '0 7 18', '5 14 27', '9 14 15', '0 9 14'], 1, "reversed로 9, 7, 5 순서로 꺼내며 enumerate가 0, 1, 2를 붙인다 → 0×9, 1×7, 2×5.", "사이트 생각상자 9·10", T),
    C("BF-07", "표준", "for i, x in enumerate(['p', 'y', 't', 'h', 'o', 'n']):\n    if i % 2 == 0:\n        print(x, end='')", ["pto", "yhn", "python", "pt", "0 2 4"], 1,
      "인덱스 0, 2, 4의 p, t, o.", "사이트 생각상자 9", T),
    C("BF-08", "표준", "a = [10, 20, 30, 40]\na.pop(a.index(30))\na.append(a.pop(0))\nprint(a)", ['[20, 40, 10]', '[10, 20, 40]', '[40, 10, 20]', '[20, 30, 40, 10]', '[20, 40]'], 1, "a.index(30) = 2 → pop(2)로 30 제거 → [10,20,40]. pop(0)으로 꺼낸 10을 맨 뒤에 붙인다 → [20,40,10].", "사이트 생각상자 2·14·15(pop(i))", T),
    C("BF-09", "표준", "a = [-7, 3, -2, 5]\nprint(max(a) - min(a), abs(min(a)))", ["12 7", "-2 7", "12 -7", "8 7", "12 2"], 1,
      "5 − (−7) = 12, |−7| = 7.", "사이트 생각상자 7·12·13", T),
    C("BF-10", "표준", "a = [4, 7, 1, 9, 3]\nprint(max(a) - min(a), sum(a) // len(a), len(a) % 2)", ['8 4 1', '8 4.8 1', '10 4 1', '8 5 1', '8 4 0'], 1, "9 − 1 = 8, 합 24 // 5 = 4(몫), 5 % 2 = 1. /였다면 4.8.", "2025 중간 선택 14 구조 변형 · 생각상자", T),
        C("BF-11", "심화", "scores = [72, 95, 88, 64, 91]\na = scores[:]\na.sort(reverse=True)\ntop = a[:3]\nprint(top, sum(top) // len(top), scores[0])", ans="[95, 91, 88] 91 72", exp="a는 scores를 잘라 만든 새 리스트라 a를 내림차순 정렬해도 scores는 그대로(첫 값 72). top = [95, 91, 88], 합 274 // 3 = 91.", src="사이트 생각상자(sort(reverse=True)) · 학습지② 슬라이싱", tid="IN-12·IN-13"),
    C("BF-12", "심화", "a = [4, 1, 4, 3, 1, 4]\ns = sorted(set(a))\nprint(s, a.count(max(a)), a.index(min(a)))", ans="[1, 3, 4] 3 1",
      exp="중복 제거 후 정렬 [1,3,4], 최댓값 4는 3번, 최솟값 1이 처음 나오는 인덱스 1.", src="사이트 생각상자 2·3·4·6", tid=T),
    C("BF-13", "심화", "a = [2, 7, 4]\na.reverse()\na.append(len(a))\nb = sorted(a)\nprint(a, b[-1] - b[0])", ["[4, 7, 2, 3] 5", "[4, 7, 2, 3] 7", "[3, 2, 7, 4] 5", "[2, 7, 4, 3] 5", "[4, 7, 2] 5"], 1,
      "reverse()는 원본을 뒤집음 [4,7,2], 길이 3 추가 → [4,7,2,3]. 정렬하면 [2,3,4,7] → 7 − 2 = 5.", "사이트 생각상자(reverse())", T),
    C("BF-14", "최고", "a = [3, 8, 2, 8, 5]\nb = sorted(a)\na.sort(reverse=True)\nc = a.pop()\nprint(a, b[c], a.index(8))", ans="[8, 8, 5, 3] 5 0",
      exp="sorted는 새 리스트 b = [2,3,5,8,8]을 만들고 a는 그대로. a.sort(reverse=True) → [8,8,5,3,2], pop()은 마지막 2를 꺼냄 → a = [8,8,5,3]. b[2] = 5, 8이 처음 나오는 인덱스 0.", src="사이트 생각상자 2·4·5·15(sort(reverse=True))", tid=T),
        C("BF-15", "심화", "data = [12, 5, 12, 7, 5, 12]\nu = list(set(data))\nu.sort(reverse=True)\nresult = []\nfor x in u:\n    result.append(data.count(x))\nprint(result, u[result.index(min(result))])", ans="[3, 1, 2] 7", exp="중복 없는 값을 내림차순으로 정렬: u = [12, 7, 5] → 개수 [3, 1, 2]. 가장 적은 개수 1은 인덱스 1 → u[1] = 7(가장 적게 나온 값).", src="사이트 생각상자 3·6·12·13(sort(reverse=True))", tid="IN-12·IN-13"),
]
