# 맹목 풀이 묶음 S4 — 문제만 (VA·IF·LP·LI)

> 정답·해설 없음. 각 문항을 먼저 스스로 풀어 답을 확정한 뒤에만 대조 파일을 연다.

## VA. 파이썬 기초 — 변수·자료형·연산자·문자열·출력
> 근거 자료: 2025 중간 선택 1·2·4·7·16, 단답 1·4 · 학습지 SUP-info-2026-02 Part 1·2 · 2025 기말 선택 5 · 사이트 f-string

**VA-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(23 // 4, 23 % 4)
```

① 5.75 3  
② 5 3  
③ 3 5  
④ 5 4  
⑤ 6 3  

**VA-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(2 ** 3 * 2)
```

① 10  
② 12  
③ 16  
④ 64  
⑤ 256  

**VA-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(type(6 / 3))
```

① <class 'int'>  
② <class 'str'>  
③ <class 'float'>  
④ 2.0  
⑤ 2  

**VA-04** [기본 · 선택형] 파이썬에서 변수명으로 사용할 수 없는 것은?

① score2  
② _rank  
③ totalSum  
④ my_name  
⑤ 2nd_score  

**VA-05** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = "3"
b = "4"
print(a + b, int(a) + int(b))
```

① 7 7  
② 34 34  
③ 34 7  
④ 7 34  
⑤ 오류 발생  

**VA-06** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print("A", "B", sep="-", end="!")
print("C")
```

① A B!C  
② A-B!
C  
③ A-B-!C  
④ A-B!C  
⑤ AB!C  

**VA-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "SANGSAN"
print(s[-3] + s[1])
```

① NA  
② SA  
③ GA  
④ AS  
⑤ SN  

**VA-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "ALGORITHM"
print(s[::2], s[1:7:3])
```

① AGRTM LO  
② LOIH LR  
③ AGRT LR  
④ ALGORITHM LR  
⑤ AGRTM LR  

**VA-09** [표준 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = 5
a += 3
a *= 2
a //= 3
a %= 4
print(a)
```

**VA-10** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 7
print(x > 5 and x % 2 == 0, not x < 3 or x == 0)
```

① False True  
② True True  
③ False False  
④ True False  
⑤ 7 True  

**VA-11** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = "10"
print(a * 2, int(a) * 2)
```

① 1010 20  
② 20 20  
③ 1010 1010  
④ 20 1010  
⑤ 오류 발생  

**VA-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a, b = 3, 8
a, b = b, a + b
a, b = b - a, a
print(a, b)
```

① 8 11  
② 11 3  
③ 3 11  
④ 3 8  
⑤ 8 3  

**VA-13** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "banana"
print(s.count("an"), len(s), "nan" in s)
```

① 3 6 True  
② 2 6 False  
③ 2 6 True  
④ 2 5 True  
⑤ 1 6 True  

**VA-14** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
t = 3725
h = t // 3600
m = t % 3600 // 60
s = t % 60
print(f"{h}:{m}:{s}")
```

① 1:62:5  
② 1:2:3725  
③ 1:2.08:5  
④ 0:62:5  
⑤ 1:2:5  

**VA-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
print(7 // 2 * 2 + 7 % 2 == 7, 10 / 4 * 2)
```

**VA-16** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "Generative"
t = s[2:5] + s[-3:] + s[0]
print(t.upper(), len(t))
```

① NERIVEG 6  
② NERIVEG 7  
③ nerIVEG 7  
④ NERAVEG 7  
⑤ NERTIVEG 8  

## IF. 조건문 — if · elif · else
> 근거 자료: 2025 중간 선택 9 · 2025 기말 선택 18 · 학습지② Part 3「세상에서 제일 매력적인 조건 구조」 · 교과 p.64 if~else

**IF-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 15
if x % 3 == 0 and x % 5 == 0:
    print("FB")
elif x % 3 == 0:
    print("F")
else:
    print(x)
```

① F  
② 15  
③ FB  
④ FB F  
⑤ F 15  

**IF-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 3
if x > 5:
    print("big")
```

① big  
② 3  
③ False  
④ 오류 발생  
⑤ 아무것도 출력되지 않는다.  

**IF-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

① A  
② B  
③ C  
④ B C  
⑤ A B  

**IF-04** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 95
if n >= 60:
    print("D")
elif n >= 90:
    print("A")
else:
    print("F")
```

① D  
② A  
③ D A  
④ F  
⑤ A D  

**IF-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 12
c = 0
if x % 2 == 0:
    c += 1
if x % 3 == 0:
    c += 10
if x % 4 == 0:
    c += 100
print(c)
```

① 1  
② 11  
③ 101  
④ 110  
⑤ 111  

**IF-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
y = 1900
if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    print("윤년")
else:
    print("평년")
```

① 윤년  
② True  
③ 윤년 평년  
④ 평년  
⑤ 오류 발생  

**IF-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
ch = "M"
if "a" <= ch <= "z":
    print("소문자")
elif "A" <= ch <= "Z":
    print("대문자")
else:
    print("기타")
```

① 소문자  
② 대문자  
③ 기타  
④ M  
⑤ 소문자 대문자  

**IF-08** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = 3
b = 12
if a > 5 or b < 10:
    print("X")
elif a < 5 and b > 10:
    print("Y")
else:
    print("Z")
```

① X  
② Z  
③ X Y  
④ Y  
⑤ 아무것도 출력되지 않는다.  

**IF-09** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = -7
b = 4
if abs(a) > b:
    if a > 0:
        r = a - b
    else:
        r = a + b
else:
    r = 0
print(r)
```

① -11  
② -3  
③ 0  
④ 3  
⑤ 11  

**IF-10** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
x = 10
if x > 5:
    x -= 3
    if x % 2 == 0:
        x *= 2
    else:
        x += 4
elif x > 2:
    x = 0
if x > 10:
    x //= 2
print(x)
```

**IF-11** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
n = 36
result = ""
if n % 2 == 0:
    result += "A"
    if n % 3 == 0:
        result += "B"
        if n % 9 == 0:
            result += "C"
    elif n % 4 == 0:
        result += "D"
else:
    result += "E"
if n > 30 and "C" in result:
    result = result[::-1]
print(result)
```

**IF-12** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
for x in [4, 9, 15]:
    if x % 3 == 0:
        if x % 5 == 0:
            print("C", end="")
        else:
            print("B", end="")
    elif x % 2 == 0:
        print("A", end="")
    else:
        print("D", end="")
```

① ABB  
② DBC  
③ ACB  
④ ABD  
⑤ ABC  

## LP. 반복문 — for·range·while·break·continue·중첩 반복
> 근거 자료: 2025 중간 선택 8·10·12·17·18, 단답 3·5·7 · 2025 기말 선택 2·4·9·18, 단답 5 · 학습지 SUP-info-2026-01 p.01–02 · 교과 p.64 for 변수명 in range()

**LP-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
for i in range(2, 15, 3):
    if i % 2 == 0:
        print(i, end=' ')
```

① 2 5 8 11 14  
② 8 14  
③ 2 8 14  
④ 2 8  
⑤ 5 11  

**LP-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = ''
for i in range(10, 0, -3):
    s += str(i)
print(s)
```

① 10741  
② 1074  
③ 10 7 4 1  
④ 22  
⑤ 107410  

**LP-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
total = 0
for i in range(1, 6):
    total += i * 2
print(total)
```

① 15  
② 20  
③ 25  
④ 30  
⑤ 40  

**LP-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
count = 0
for ch in "information":
    if ch in "aeiou":
        count += 1
print(count)
```

① 3  
② 4  
③ 5  
④ 6  
⑤ 11  

**LP-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = 0
for i in range(1, 11):
    if i % 4 == 0:
        continue
    s += i
print(s)
```

① 12  
② 43  
③ 45  
④ 47  
⑤ 55  

**LP-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 1
while n < 50:
    n *= 3
print(n)
```

① 27  
② 50  
③ 54  
④ 81  
⑤ 243  

**LP-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 40725
c = 0
while n > 0:
    n //= 10
    c += 1
print(c)
```

① 0  
② 4  
③ 5  
④ 6  
⑤ 40725  

**LP-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
for i in range(1, 4):
    print("*" * i, end=" ")
```

① ***  
② *** ** *  
③ ** *** ****  
④ * **  
⑤ * ** ***  

**LP-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
i = 10
s = 0
while i > 0:
    i -= 2
    if i % 3 == 0:
        continue
    s += i
print(s)
```

① 12  
② 14  
③ 18  
④ 20  
⑤ 30  

**LP-10** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
total = 0
for i in range(1, 4):
    for j in range(1, 4):
        if j > i:
            break
        total += i * j
print(total)
```

① 14  
② 18  
③ 20  
④ 25  
⑤ 36  

**LP-11** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
n = 2025
d = 0
while n > 0:
    d += n % 10
    n //= 10
print(d)
```

**LP-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = 0
for i in range(4):
    for j in range(i, 4):
        s += j - i
print(s)
```

① 4  
② 6  
③ 10  
④ 16  
⑤ 20  

**LP-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
n = 6
steps = 0
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = 3 * n + 1
    steps += 1
print(steps)
```

**LP-14** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
total = 0
for i in range(1, 5):
    for j in range(i, 5):
        if (i + j) % 3 == 0:
            total += i * j
print(total)
```

**LP-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
count = 0
for n in range(2, 31):
    is_prime = True
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        count += 1
print(count)
```

**LP-16** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
result = 1
i = 1
while True:
    result *= i
    if result > 100:
        break
    i += 2
print(i, result)
```

① 7 105  
② 5 15  
③ 9 945  
④ 7 15  
⑤ 6 105  

## LI. 리스트 — 인덱싱·슬라이싱·변경·2차원 리스트
> 근거 자료: 2025 중간 선택 4·11·13·15, 단답 2·6 · 학습지② Part 1·2·5·6 · 학습지① Quiz 10

**LI-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [10, 20, 30, 40, 50]
print(a[-1] + a[0])
```

① 40  
② 50  
③ 60  
④ 90  
⑤ 1050  

**LI-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [3, 6, 9, 12, 15, 18]
print(a[-4:-1])
```

① [9, 12, 15, 18]  
② [6, 9, 12]  
③ [9, 12, 15]  
④ [12, 15, 18]  
⑤ [15, 12, 9]  

**LI-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [1, 2, 3]
a.append(4)
a[0] = 9
print(a)
```

① [1, 2, 3, 4]  
② [9, 2, 3, 4]  
③ [9, 1, 2, 3, 4]  
④ [4, 2, 3, 9]  
⑤ [9, 2, 3]  

**LI-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
m = [[1, 2, 3], [4, 5, 6]]
print(m[1][2] + m[0][1])
```

① 5  
② 6  
③ 7  
④ 8  
⑤ 9  

**LI-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
num = [5, 10, 15, 20, 25]
del num[0]
num.insert(1, 12)
num.remove(20)
print(num)
```

① [5, 12, 10, 15, 25]  
② [10, 15, 12, 25]  
③ [12, 10, 15, 25]  
④ [10, 12, 15, 25]  
⑤ [10, 12, 15, 20]  

**LI-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [1, 4, 2, 4, 3, 4]
a.remove(4)
print(a, len(a))
```

① [1, 2, 3] 3  
② [1, 4, 2, 4, 3] 5  
③ [1, 2, 4, 3, 4] 6  
④ [1, 4, 2, 3, 4] 5  
⑤ [1, 2, 4, 3, 4] 5  

**LI-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [2, 5, 8, 11]
for i in range(len(a)):
    if i % 2 == 1:
        a[i] = a[i] * 10
print(a)
```

① [20, 5, 80, 11]  
② [2, 5, 8, 11]  
③ [2, 50, 8, 110]  
④ [20, 50, 80, 110]  
⑤ [2, 50, 80, 110]  

**LI-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [10, 20, 30, 40, 50]
print(a[::-1][1:3])
```

① [40, 30]  
② [20, 30]  
③ [50, 40]  
④ [30, 40]  
⑤ [40, 30, 20]  

**LI-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
s = 0
for i in range(3):
    s += m[i][i]
print(s)
```

① 6  
② 12  
③ 15  
④ 24  
⑤ 45  

**LI-10** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
m = [[3, 1, 4], [1, 5, 9], [2, 6, 5]]
col = [0, 0, 0]
for r in m:
    for j in range(3):
        col[j] += r[j]
print(col)
```

① [8, 15, 13]  
② [6, 12, 18]  
③ [3, 1, 4]  
④ [6, 12, 18, 36]  
⑤ [18, 12, 6]  

**LI-11** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [[1, 2], [3, 4], [5, 6]]
print(len(a), len(a[0]), a[-1][-2])
```

① 6 2 5  
② 3 2 6  
③ 2 3 5  
④ 3 2 5  
⑤ 3 3 5  

**LI-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
word = list("PYTHON")
word[1], word[4] = word[4], word[1]
print("".join(word[::2]))
```

① PTO  
② OHN  
③ PYT  
④ PTY  
⑤ POT  

**LI-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = [4, 7, 1, 8, 5, 2]
b = []
for i in range(len(a) - 1):
    if a[i] < a[i + 1]:
        b.append(a[i + 1] - a[i])
print(b, sum(b))
```

**LI-14** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
m = [[7, 2, 9], [4, 9, 1], [3, 8, 6]]
best = m[0][0]
pos = (0, 0)
for i in range(3):
    for j in range(3):
        if m[i][j] > best:
            best = m[i][j]
            pos = (i, j)
print(best, pos)
```

**LI-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = [1, 2, 3, 4, 5, 6]
b = a[1::2] + a[::2]
b[0] = b[-1] * 2
print(b)
```

