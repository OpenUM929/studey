CODE = "TR"
TITLE = "데이터 암호화의 개념과 전치형 암호"
BASIS = "교과서 Ⅱ-1 pp.59–60·64 (평문·암호문·암호화·복호화·키, 단순 전치·이중 전치·레일 펜스, 파이썬 전치 예제) + 2025 기말 선택 12 + 학습 사이트 '암호화 실습'(text[k-1])"
T = "교과Ⅱ-1 전치 암호(카탈로그 미등재)"
GA = "ㄱ, ㄴ|ㄱ, ㄷ|ㄴ, ㄹ|ㄱ, ㄷ, ㄹ|ㄴ, ㄷ, ㄹ".split("|")
RULE = "(단, 암호화 키의 i번째 수가 k이면 암호문의 i번째 글자는 평문의 k번째 글자이다.)"


def enc(p, key):
    return "".join(p[k - 1] for k in key)


def dec(c, key):
    r = [""] * len(key)
    for i, k in enumerate(key):
        r[k - 1] = c[i]
    return "".join(r)


def double(grid_rows, rkey, ckey):
    rows = [grid_rows[k - 1] for k in rkey]
    return "".join(enc(r, ckey) for r in rows)


def find_key(p, c):
    return "-".join(str(p.index(ch) + 1) for ch in c)


def inverse(key):
    inv = [0] * len(key)
    for i, k in enumerate(key):
        inv[k - 1] = i + 1
    return inv


ITEMS = [
    dict(id="TR-01", tier="기본", form="선택",
         q="암호화의 대상이 되는 데이터로, 모든 사람이 읽을 수 있는 원본 데이터를 일컫는 말로 가장 적절한 것은?",
         ch=["암호문", "평문", "암호화 키", "복호화 키", "문자 집합"], ans=2,
         exp="평문(Plaintext)에 암호화 기술을 적용해 만든 것이 암호문(Cyphertext)이다.", src="교과 p.59", tid=T),
    dict(id="TR-02", tier="기본", form="선택",
         q="(가)~(다)에 들어갈 말을 순서대로 옳게 짝지은 것은?",
         box="송신자: 평문 →( 가 )→ ( 나 ) →( 다 )→ 평문 :수신자",
         ch=["암호화 – 암호문 – 복호화", "복호화 – 암호문 – 암호화", "암호화 – 평문 – 복호화", "인코딩 – 암호문 – 디코딩", "복호화 – 평문 – 암호화"], ans=1,
         exp="평문을 암호화하면 암호문이 되고, 암호문을 복호화하면 평문이 된다.", src="교과 p.59 그림 Ⅱ-6", tid=T),
    dict(id="TR-03", tier="기본", form="선택",
         q="데이터 암호화를 하는 목적으로 가장 적절한 것은?",
         ch=["데이터의 크기를 줄여 저장 공간을 아끼기 위해", "허락받지 않은 사용자가 데이터를 확인하거나 수정하는 것을 막기 위해",
             "데이터를 특정 기준에 따라 순서대로 나열하기 위해", "원하는 데이터를 빠르게 찾기 위해", "여러 장치를 하나의 통신망으로 연결하기 위해"], ans=2,
         exp="암호화는 개인 정보와 같은 중요한 데이터를 안전하게 관리·보호하는 데 사용한다.", src="교과 p.59", tid=T),
    dict(id="TR-04", tier="기본", form="선택",
         q="전치형 암호화 기법에 대한 설명으로 가장 적절한 것은?",
         ch=["문자나 기호를 다른 문자나 기호로 교체한다.", "문자 집합 안에서 문자나 기호의 순서를 바꾼다.", "알파벳을 일정한 거리만큼 이동한다.",
             "암호화와 복호화에 서로 다른 키를 사용한다.", "반복되는 문자열을 짧은 기호로 바꾼다."], ans=2,
         exp="전치(轉置)는 위치를 바꾸는 것. ①③은 치환형, ④는 비대칭 키, ⑤는 키워드 인코딩.", src="교과 p.60", tid=T),
    dict(id="TR-05", tier="기본", form="선택",
         q="다음 중 전치형 암호화 기법에 해당하는 것은?",
         ch=["카이사르 암호", "단일 치환 암호", "레일 펜스 암호", "허프만 코딩", "런 렝스 부호화"], ans=3,
         exp="전치형: 단순 전치 암호, 레일 펜스 암호. 치환형: 카이사르, 단일 치환. ④⑤는 압축 기법.", src="교과 p.60", tid=T),
    dict(id="TR-06",
         tier="표준",
         form="선택",
         q="평문 SMILE을 키 3-1-5-2-4로 암호화하려고 한다. (가) 올바른 방식(암호문 i번째 자리에 평문의 k번째 글자를 가져옴)의 결과와 (나) 키를 반대로 적용한 방식(평문 i번째 글자를 암호문의 k번째 자리에 둠)의 결과를 순서대로 옳게 짝지은 것은? (k는 키의 i번째 수)",
         ch=['ISEML, MLSEI', 'MLSEI, ISEML', 'ISEML, ISEML', 'SMILE, ISEML', 'ISEML, ELIMS'],
         ans=1,
         check=lambda: "1" if (enc("SMILE", [3, 1, 5, 2, 4]), dec("SMILE", [3, 1, 5, 2, 4])) == ("ISEML", "MLSEI") else "x",
         ch_is_output=False,
         exp="(가) 3번째 I, 1번째 S, 5번째 E, 2번째 M, 4번째 L → ISEML. (나) S는 3번째 자리, M은 1번째, I는 5번째, L은 2번째, E는 4번째 자리에 놓여 MLSEI. 키를 적용하는 방향이 바뀌면 결과가 달라진다.",
         src="교과 p.60(3-1-6-2-5-4 예시) · 사이트 text[k-1]",
         tid=T),
    dict(id="TR-07", tier="기본", form="선택",
         q="암호화 키에 대한 설명으로 가장 적절한 것은?",
         ch=["암호화 키가 단순할수록 안전한 암호화가 가능하다.", "암호화 키가 복잡할수록 안전한 암호화가 가능하다.", "암호문을 해독할 때는 키가 필요 없다.",
             "단순 전치 암호에서는 키의 순서가 달라져도 결과가 같다.", "암호화 키와 복호화 키는 항상 서로 다른 키이다."], ans=2,
         exp="키가 복잡할수록 안전하며, 암호문을 정확히 해독하려면 올바른 복호화 키가 있어야 한다. 대칭 키 암호는 같은 키를 쓴다.", src="교과 pp.59–60", tid=T),
    dict(id="TR-08",
         tier="표준",
         form="단답",
         q="평문 SECRET을 키 6-5-4-3-2-1로 단순 전치 암호화하고, 그 결과를 같은 키로 한 번 더 암호화하였다. 최종 결과를 쓰시오. (단, 암호화 키의 i번째 수가 k이면 암호문의 i번째 글자는 평문의 k번째 글자이다.)",
         ans="SECRET",
         check=lambda: enc(enc("SECRET", [6, 5, 4, 3, 2, 1]), [6, 5, 4, 3, 2, 1]),
         exp="키 6-5-4-3-2-1은 거꾸로 읽기(교과서 CAESAR → RASEAC)이므로 한 번이면 TERCES, 두 번 거꾸로 읽으면 원래대로 SECRET이 된다.",
         src="교과 p.64",
         tid=T),
    dict(id="TR-09",
         tier="표준",
         form="단답",
         q="암호화 키 4-1-3-2로 단순 전치 암호화한 암호문이 '학정과보'이다. 원래의 평문을 쓰시오. (단, 암호화 키의 i번째 수가 k이면 암호문의 i번째 글자는 평문의 k번째 글자이다.)",
         ans="정보과학",
         check=lambda: dec("학정과보", [4, 1, 3, 2]),
         exp="암호문 1번째 '학'은 평문 4번째, 2번째 '정'은 평문 1번째, 3번째 '과'는 평문 3번째, 4번째 '보'는 평문 2번째 → 정 보 과 학.",
         src="교과 p.60(복호화 그림)",
         tid=T),
    dict(id="TR-10", tier="표준", form="선택",
         q="파이썬 코드의 출력 결과로 가장 적절한 것은?",
         code='word = "PYTHON"\nencryption_word = ""\nfor i in range(len(word)-1, -1, -1):\n    encryption_word += word[i]\nprint("암호문 출력:", encryption_word)',
         ch=["암호문 출력: NOHTYP", "암호문 출력: PYTHON", "암호문 출력: NOHTY", "암호문 출력: OHTYP", "암호문 출력:NOHTYP"], ans=1, run=True,
         exp="i는 5, 4, 3, 2, 1, 0 (끝값 -1은 포함하지 않음). print의 쉼표는 공백 한 칸을 넣는다.", src="교과 p.64 따라 하며 예제 배우기", tid="IN-05·IN-14 + 교과Ⅱ-1"),
    dict(id="TR-11",
         tier="표준",
         form="선택",
         q="파이썬 코드의 출력 결과로 가장 적절한 것은?",
         code="def encrypt(text, key):\n    result = \"\"\n    for k in key:\n        result = text[k-1] + result\n    return result\nprint(encrypt(\"planet\", [2, 4, 6, 1, 3, 5]))",
         ch=['eaptnl', 'lntpae', 'pltnae', 'eantpl', 'laepnt'],
         ans=1,
         run=True,
         exp="가져온 글자를 result의 앞에 붙인다. 가져오는 순서는 l, n, t, p, a, e이므로 결과는 거꾸로 쌓인 eaptnl. result + text[k-1]로 읽으면 lntpae(함정).",
         src="2025 기말 선택 12 구조 변형(앞에 붙이기)",
         tid="IN-19·IN-14 + 교과Ⅱ-1"),
    dict(id="TR-12", tier="표준", form="선택",
         q="단순 전치 암호의 특징과 그 보완 방법에 대한 설명으로 가장 적절한 것은?",
         ch=["전치형 암호 중 가장 복잡해 해독이 매우 어렵다.", "간단해서 사용이 쉬운 만큼 해독도 쉬워, 여러 번 수행하거나 다른 기법과 같이 사용하기도 한다.",
             "문자를 다른 문자로 바꾸므로 원래 글자가 암호문에 남지 않는다.", "암호화 키 없이 문자를 무작위로 섞는다.", "한 번 암호화하면 같은 키로도 복호화할 수 없다."], ans=2,
         exp="교과서 서술 그대로. 이중 전치 암호가 두 번 수행하는 예이다.", src="교과 p.60", tid=T),
    dict(id="TR-13", tier="표준", form="선택",
         q="평문 HELLO를 암호화한 결과 중 전치형 암호화로 만들어질 수 있는 것은?",
         ch=["KHOOR", "JGNNQ", "LHEOL", "IFMMP", "IFMMQ"], ans=3,
         exp="전치형은 글자는 그대로 두고 순서만 바꾼다. LHEOL은 H, E, L, L, O를 그대로 쓴 재배열(키 3-1-2-5-4). 나머지는 글자가 바뀐 치환형.", src="교과 pp.60·62 · 사이트 암호화 실습", tid=T),
    dict(id="TR-14", tier="기본", form="선택",
         q="'문자 집합(Character Set)'의 뜻으로 가장 적절한 것은?",
         ch=["암호화에 사용하는 키를 모아 둔 표", "컴퓨터의 출력 장치로 표현할 수 있는 글자들의 집합으로 숫자, 문자, 특수 문자 등으로 이루어진다",
             "자주 쓰이는 문자열을 기호로 바꾼 목록", "알파벳 26자만을 모은 집합", "암호문에 사용된 글자의 개수"], ans=2,
         exp="교과서 날개 용어 정의.", src="교과 p.60 날개", tid=T),
    dict(id="TR-15", tier="심화", form="단답",
         q="평문 SECRET을 2행 3열 표에 가로로 쓴 뒤, 이중 전치 암호로 암호화하였다. 첫 번째 키 (2, 1)로 행을, 두 번째 키 (3, 1, 2)로 열을 재배열하고 가로로 읽은 암호문을 쓰시오. (단, 키의 i번째 수가 k이면 재배열한 표의 i번째 행(열)에는 원래 표의 k번째 행(열)이 온다.)",
         ans="TRECSE", check=lambda: double(["SEC", "RET"], [2, 1], [3, 1, 2]),
         exp="SEC / RET → 행 (2,1): RET / SEC → 열 (3,1,2): TRE / CSE → TRECSE.", src="교과 p.60 더 알기(이중 전치 암호)", tid=T),
    dict(id="TR-16", tier="심화", form="선택",
         q="파이썬 코드의 출력 결과로 가장 적절한 것은?",
         code='def decrypt(cipher, key):\n    result = ["", "", "", ""]\n    for i in range(len(key)):\n        result[key[i]-1] = cipher[i]\n    return "".join(result)\nprint(decrypt("TSRA", [2, 1, 4, 3]))',
         ch=["STAR", "TSRA", "ARTS", "RATS", "STRA"], ans=1, run=True,
         exp="i=0: result[1]=T, i=1: result[0]=S, i=2: result[3]=R, i=3: result[2]=A → S T A R. 암호화(평문[k-1]을 가져옴)와 반대로 '제자리에 넣는다'.", src="교과 p.60 복호화 · p.65 join", tid="IN-19·IN-11 + 교과Ⅱ-1"),
    dict(id="TR-17", tier="심화", form="선택",
         q="파이썬 코드의 출력 결과로 가장 적절한 것은?",
         code='def encrypt(text, key):\n    result = ""\n    for k in key:\n        result += text[k-1]\n    return result\nkey = [2, 3, 4, 5, 1]\nc = encrypt("ABCDE", key)\nc = encrypt(c, key)\nprint(c)',
         ch=["CDEAB", "BCDEA", "ABCDE", "EABCD", "DEABC"], ans=1, run=True,
         exp="1회: BCDEA, 같은 키로 한 번 더: CDEAB. 단순 전치를 여러 번 수행하는 보완 방법의 예.", src="교과 p.60(여러 번 수행)", tid="IN-19 + 교과Ⅱ-1"),
    dict(id="TR-18", tier="심화", form="선택",
         q="암호화와 키에 대한 설명으로 옳은 것만을 <보기>에서 있는 대로 고른 것은?",
         box="ㄱ. 암호문을 정확하게 해독하려면 올바른 복호화 키가 있어야 한다.\nㄴ. 암호화 키가 단순할수록 안전한 암호화가 가능하다.\nㄷ. 단순 전치 암호에서는 암호화 키인 문자 배열 순서에 따라 암호화와 복호화의 결과가 달라진다.\nㄹ. 전치형 암호화 기법은 문자를 다른 문자로 교체한다.",
         ch=GA, ans=2, exp="ㄴ 키가 복잡할수록 안전. ㄹ은 치환형의 설명.", src="교과 pp.59–60", tid=T),
    dict(id="TR-19",
         tier="최고",
         form="단답",
         q="평문 PYTHON을 단순 전치 암호화하였더니 암호문 YHNPTO가 되었다. 이 암호문을 같은 키로 한 번 더 암호화한 결과를 쓰시오. (단, 암호화 키의 i번째 수가 k이면 암호문의 i번째 글자는 평문의 k번째 글자이다.)",
         ans="HPOYNT",
         check=lambda: enc("YHNPTO", [int(x) for x in find_key("PYTHON", "YHNPTO").split("-")]),
         exp="먼저 키를 찾는다: Y(2) H(4) N(6) P(1) T(3) O(5) → 키 2-4-6-1-3-5. 이 키를 YHNPTO에 적용하면 2번째 H, 4번째 P, 6번째 O, 1번째 Y, 3번째 N, 5번째 T → HPOYNT. 키를 반대 방향(4-1-5-2-6-3)으로 잘못 세우면 다른 답이 나온다.",
         src="교과 p.60 · 사이트 암호화 실습(키 역추론 후 재적용)",
         tid=T),
    dict(id="TR-20",
         tier="심화",
         form="단답",
         q="평문 '정보수업시간에암호를배움'(12글자)을 3행 4열 표에 가로로 쓴 뒤 이중 전치 암호로 암호화하였다. 첫 번째 키 (2, 1, 3)으로 행을, 두 번째 키 (4, 3, 1, 2)로 열을 재배열하고 가로로 읽은 암호문을 쓰시오. (단, 키의 i번째 수가 k이면 재배열한 표의 i번째 행(열)에는 원래 표의 k번째 행(열)이 온다.)",
         ans="암에시간업수정보움배호를",
         check=lambda: double(["정보수업", "시간에암", "호를배움"], [2, 1, 3], [4, 3, 1, 2]),
         exp="정보수업 / 시간에암 / 호를배움 → 행 (2,1,3): 시간에암 / 정보수업 / 호를배움 → 열 (4,3,1,2): 암에시간 / 업수정보 / 움배호를. 교과서 예시와 같은 3행·키 (2,1,3)·(4,3,1,2) 규모.",
         src="교과 p.60 더 알기(이중 전치 암호, 같은 키 규모)",
         tid=T),
    dict(id="TR-21", tier="최고", form="단답",
         q="파이썬 코드의 출력 결과를 쓰시오.",
         code='word = "ENCRYPTION"\nenc = ""\nfor i in range(len(word)-1, -1, -2):\n    enc += word[i]\nfor i in range(len(word)-2, -1, -2):\n    enc += word[i]\nprint(enc)',
         ans="NIPRNOTYCE", run=True,
         exp="첫 반복 i = 9, 7, 5, 3, 1 → N I P R N, 둘째 반복 i = 8, 6, 4, 2, 0 → O T Y C E.", src="교과 p.64 예제 확장(range 간격)", tid="IN-05·IN-14 + 교과Ⅱ-1"),
    dict(id="TR-22",
         tier="최고",
         form="선택",
         q="평문을 암호화 키 3-1-6-2-5-4로 단순 전치 암호화하였다. 교과서처럼 같은 키로 글자를 '제자리로 되돌려 놓는' 복호화를 하지 않고, 암호화와 똑같은 방식(새 문자열의 i번째 자리에 받은 문자열의 k번째 글자를 가져옴)의 재배열만 한 번 더 적용하여 평문을 되찾으려면 어떤 키를 써야 하는가? (k는 키의 i번째 수)",
         ch=['2-4-1-6-5-3', '3-1-6-2-5-4', '4-5-2-6-1-3', '6-5-4-3-2-1', '2-4-6-1-5-3'],
         ans=1,
         check=lambda: str(1 + ["2-4-1-6-5-3", "3-1-6-2-5-4", "4-5-2-6-1-3", "6-5-4-3-2-1", "2-4-6-1-5-3"].index("-".join(map(str, inverse([3, 1, 6, 2, 5, 4]))))),
         ch_is_output=False,
         exp="평문 1번째 글자는 암호문 2번째, 2번째는 4번째, 3번째는 1번째, 4번째는 6번째, 5번째는 5번째, 6번째는 3번째에 있다 → 2-4-1-6-5-3. 검산: 터데화이호암 → 데이터암호화. 교과서의 복호화는 같은 키 3-1-6-2-5-4로 '되돌려 놓는' 방식이라, 가져오는 방식으로만 쓰려면 키가 달라진다.",
         src="교과 p.60(데이터암호화 ↔ 터데화이호암)",
         tid=T),
    dict(id="TR-23", tier="최고", form="선택",
         q="파이썬 코드의 출력 결과로 가장 적절한 것은? (단, 슬라이싱에서 끝 인덱스가 문자열 길이를 넘으면 있는 데까지만 잘라 온다.)",
         code='plain = "DATAKEY"\nkey = [3, 1, 2]\nresult = ""\nfor start in range(0, len(plain), 3):\n    block = plain[start:start+3]\n    for k in key:\n        if k <= len(block):\n            result += block[k-1]\nprint(result)',
         ch=["TDAEAKY", "TDAEAK", "TDAEKAY", "DATAKEY", "TDAKEAY"], ans=1, run=True,
         exp="3글자씩 끊어 키를 적용: DAT→TDA, AKE→EAK, Y는 블록 길이 1이라 k=1만 통과 → Y. 결과 TDAEAKY.", src="교과 p.60 단순 전치 + 슬라이싱·조건문", tid="IN-10·IN-04 + 교과Ⅱ-1"),
]
