from helper import C

CODE = "IF"
TITLE = "조건문 — if · elif · else"
BASIS = "2025 중간 선택 9 · 2025 기말 선택 18 · 학습지② Part 3「세상에서 제일 매력적인 조건 구조」 · 교과 p.64 if~else"
T = "IN-04"

ITEMS = [
    C("IF-01", "기본", 'x = 15\nif x % 3 == 0 and x % 5 == 0:\n    print("FB")\nelif x % 3 == 0:\n    print("F")\nelse:\n    print(x)',
      ["FB", "F", "15", "FB F", "F 15"], 1, "15는 3과 5의 공배수 → 첫 조건만 실행하고 끝난다.", "학습지② Part 3", T),
    C("IF-02", "기본", 'x = 3\nif x > 5:\n    print("big")',
      ["big", "3", "False", "아무것도 출력되지 않는다.", "오류 발생"], 4, "조건이 거짓이고 else가 없으므로 아무것도 출력하지 않는다.", "2025 중간 선택 9", T),
    C("IF-03", "기본", 'score = 85\nif score >= 90:\n    print("A")\nelif score >= 80:\n    print("B")\nelse:\n    print("C")',
      ["A", "B", "C", "B C", "A B"], 2, "85 >= 90 거짓, 85 >= 80 참.", "학습지② Part 3", T),
    C("IF-04", "표준", 'n = 95\nif n >= 60:\n    print("D")\nelif n >= 90:\n    print("A")\nelse:\n    print("F")',
      ["D", "A", "D A", "F", "A D"], 1, "위에서부터 처음 참인 조건 하나만 실행. 95 >= 60이 먼저 참 → D. 조건 순서 함정.", "2025 중간 선택 9", T),
    C("IF-05", "표준", "x = 12\nc = 0\nif x % 2 == 0:\n    c += 1\nif x % 3 == 0:\n    c += 10\nif x % 4 == 0:\n    c += 100\nprint(c)",
      ["111", "1", "11", "101", "110"], 1, "if를 따로 세 번 썼으므로 세 조건을 모두 검사한다(elif였다면 1).", "학습지② Part 3", T),
    C("IF-06", "표준", 'y = 1900\nif (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:\n    print("윤년")\nelse:\n    print("평년")',
      ["윤년", "평년", "True", "윤년 평년", "오류 발생"], 2, "1900은 4와 100의 배수라 앞 괄호가 거짓, 400의 배수가 아니라 뒤도 거짓.", "2025 중간 선택 2·9", "IN-03·IN-04"),
    C("IF-07", "표준", 'ch = "M"\nif "a" <= ch <= "z":\n    print("소문자")\nelif "A" <= ch <= "Z":\n    print("대문자")\nelse:\n    print("기타")',
      ["대문자", "소문자", "기타", "M", "소문자 대문자"], 1, "'A' <= 'M' <= 'Z'가 참. 교과서 치환 암호 코드의 'A' <= char <= 'Z'와 같은 연쇄 비교.", "교과 p.65 · 학습지② Part 3", "IN-03·IN-04"),
    C("IF-08", "표준", 'a = 3\nb = 12\nif a > 5 or b < 10:\n    print("X")\nelif a < 5 and b > 10:\n    print("Y")\nelse:\n    print("Z")',
      ["Y", "X", "Z", "X Y", "아무것도 출력되지 않는다."], 1, "첫 조건: 거짓 or 거짓 = 거짓. 둘째: 참 and 참 = 참.", "2025 중간 선택 9", "IN-03·IN-04"),
    C("IF-09", "표준", "a = -7\nb = 4\nif abs(a) > b:\n    if a > 0:\n        r = a - b\n    else:\n        r = a + b\nelse:\n    r = 0\nprint(r)",
      ["-3", "-11", "3", "0", "11"], 1, "abs(-7) = 7 > 4, a는 음수 → r = -7 + 4 = -3.", "학습지② Part 3 · 사이트 abs", "IN-04"),
    C("IF-10", "심화", "x = 10\nif x > 5:\n    x -= 3\n    if x % 2 == 0:\n        x *= 2\n    else:\n        x += 4\nelif x > 2:\n    x = 0\nif x > 10:\n    x //= 2\nprint(x)",
      ans="5", exp="10 > 5 → x = 7 → 홀수라 x = 11. 이어서 별도의 if: 11 > 10 → 11 // 2 = 5.", src="2025 기말 선택 18 · 학습지② Part 3", tid=T),
        C("IF-11", "심화", "n = 36\nresult = \"\"\nif n % 2 == 0:\n    result += \"A\"\n    if n % 3 == 0:\n        result += \"B\"\n        if n % 9 == 0:\n            result += \"C\"\n    elif n % 4 == 0:\n        result += \"D\"\nelse:\n    result += \"E\"\nif n > 30 and \"C\" in result:\n    result = \"\".join(reversed(result))\nprint(result)", ans="CBA", exp="36은 짝수(A), 3의 배수(B), 9의 배수(C) → ABC. elif n % 4는 앞 if가 참이라 건너뜀. 36 > 30이고 C 포함 → reversed로 거꾸로 읽어 join → CBA.", src="학습지② Part 3 · 사이트 생각상자 reversed · 교과 p.65 join", tid="IN-04·IN-14"),
    C("IF-12", "심화", 'for x in [4, 9, 15]:\n    if x % 3 == 0:\n        if x % 5 == 0:\n            print("C", end="")\n        else:\n            print("B", end="")\n    elif x % 2 == 0:\n        print("A", end="")\n    else:\n        print("D", end="")',
      ["ABC", "ABB", "DBC", "ACB", "ABD"], 1, "4: 3의 배수 아님, 짝수 → A. 9: 3의 배수, 5의 배수 아님 → B. 15: 둘 다 → C.", "2025 기말 선택 18", "IN-04·IN-06"),
    C("IF-13", "최고", "x = 12\nlog = \"\"\nfor step in range(6):\n    if x % 3 == 0:\n        x = x // 3\n        log += \"D\"\n    elif x % 2 == 0:\n        x = x + 5\n        log += \"A\"\n    else:\n        x = x * 2\n        log += \"M\"\nprint(x, log)", ans="7 DADDMA", exp="12는 짝수이지만 3의 배수 검사가 먼저라 D → 4, 4 A → 9, 9 D → 3, 3 D → 1, 1 M → 2, 2 A → 7. 6번 반복마다 바뀐 x로 다시 판정한다. 조건 순서를 거꾸로(짝수 먼저) 읽으면 첫 단계에서 12 + 5 = 17로 가 완전히 다른 답이 된다.", src="2025 기말 선택 18 · 학습지② Part 3 · 반복 안 다중 분기", tid="IN-04·IN-06·IN-26"),
]
