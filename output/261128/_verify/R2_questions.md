# 재풀이 묶음 R2 — 문제만 (1차 맹목 풀이 지적 반영 후 내용이 바뀐 문항)

**NW-21** [심화 · 선택형] <보기>는 한 학교의 네트워크 구축 계획이다. 각 장소에 더 알맞은 네트워크 (A), (B)와 그렇게 고른 이유를 옳게 짝지은 것은?

> · 성적 처리 서버: 학교 서버실에 있는 컴퓨터로, 전교생의 성적 자료를 저장하고 교무실 컴퓨터와 대용량 파일을 주고받는다. → ( A ) 네트워크
> · 운동장 행사장: 축제 날 운동장 곳곳에 부스가 설치되고, 학생들이 각자의 스마트 기기로 행사 안내 페이지에 접속한다. → ( B ) 네트워크

① A 유선 – 설치·유지 비용이 적음 / B 무선 – 이동성이 뛰어남  
② A 유선 – 보안에 강함 / B 무선 – 유선보다 보안이 강함  
③ A 유선 – 빠르고 안정적 / B 무선 – 신호 간섭이 생기지 않음  
④ A 유선 – 케이블이 손상돼도 전송에 문제가 없음 / B 무선 – 여러 장치를 함께 연결하기 좋음  
⑤ A 유선 – 보안에 강함 / B 무선 – 이동성이 뛰어남  

**SE-17** [심화 · 선택형] 정렬된 데이터를 이진 탐색과 순차 탐색으로 찾을 때에 대한 설명으로 옳은 것만을 <보기>에서 있는 대로 고른 것은? (단, 이진 탐색의 중간 인덱스는 (시작 인덱스 + 마지막 인덱스)를 2로 나눈 몫이고, 중간값과 한 번 비교할 때마다 탐색 횟수 1번으로 센다. 순차 탐색은 처음부터 차례로 비교하다가 찾으면 멈추고, 찾지 못하면 마지막 데이터까지 비교한다.)

> 인덱스: [0] [1] [2] [3] [4] [5] [6] [7] [8] [9] [10] [11] [12]
> 데이터:  1   3   5   7  11  13  17  19  23  29  31   37   41
> <보기>
> ㄱ. 1을 찾을 때는 순차 탐색이 이진 탐색보다 탐색 횟수가 적다.
> ㄴ. 41을 찾을 때 이진 탐색의 탐색 횟수는 4번이다.
> ㄷ. 이진 탐색은 어떤 값을 찾든 순차 탐색보다 탐색 횟수가 적다.
> ㄹ. 데이터에 없는 값 4를 찾으면 순차 탐색은 13번 비교한다.

① ㄱ, ㄴ  
② ㄱ, ㄷ  
③ ㄴ, ㄹ  
④ ㄱ, ㄴ, ㄹ  
⑤ ㄴ, ㄷ, ㄹ  

**CM-19** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "AAABBCDDDD"
result = ""
cnt = 1
for i in range(1, len(s)):
    if s[i] == s[i-1]:
        cnt += 1
    else:
        result += f"{s[i-1]}{cnt}"
        cnt = 1
result += f"{s[-1]}{cnt}"
print(result)
```

① A3B2D4  
② A3B2C1D4  
③ A3B2C1D3  
④ A2B2C1D4  
⑤ AAABBCDDDD  

**CM-21** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
s = "AAAAAAAAAAAABBBC"
r = ""
i = 0
while i < len(s):
    j = i
    while j < len(s) and s[j] == s[i]:
        j += 1
    r += f"{s[i]}{j - i}"
    i = j
print(r, int((1 - len(r) / len(s)) * 100))
```

**TR-16** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def decrypt(cipher, key):
    result = ["", "", "", ""]
    for i in range(len(key)):
        result[key[i]-1] = cipher[i]
    return "".join(result)
print(decrypt("TSRA", [2, 1, 4, 3]))
```

① STAR  
② TSRA  
③ ARTS  
④ RATS  
⑤ STRA  

**SO-26** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
arr = [2, 1, 3, 5, 4]
n = len(arr)
passes = 0
for i in range(n - 1):
    swapped = False
    for j in range(n - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            swapped = True
    passes += 1
    if swapped == False:
        break
print(passes, arr)
```

① 2 [1, 2, 3, 4, 5]  
② 1 [1, 2, 3, 4, 5]  
③ 4 [1, 2, 3, 4, 5]  
④ 3 [1, 2, 3, 4, 5]  
⑤ 2 [1, 2, 3, 5, 4]  

**VA-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(6 / 3, 7 // 2)
```

① 2 3  
② 2.0 3.5  
③ 2.0 3  
④ 2 3.5  
⑤ 3 2.0  

**VA-06** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print("A", "B", end="!")
print("C")
```

① AB!C  
② A B!  
③ A B! C  
④ A B!C  
⑤ A B C!  

**VA-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "ALGORITHM"
print(s[2:6], s[-3:])
```

① GORIT THM  
② LGOR THM  
③ GORI HM  
④ GOR THM  
⑤ GORI THM  

**VA-10** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 7
print(x > 5 and x % 2 == 0, x >= 3 or x == 0)
```

① False True  
② True True  
③ False False  
④ True False  
⑤ 7 True  

**VA-11** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = "10"
print(a + a, int(a) + int(a))
```

① 1010 20  
② 20 20  
③ 1010 1010  
④ 20 1010  
⑤ 오류 발생  

**VA-16** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = "Information"
t = s[-4:] + s[:2]
print(t.upper(), t.count("n"))
```

① TIONIN 1  
② TIONIN 2  
③ TIONINF 2  
④ tionIn 2  
⑤ TIONIN 3  

**VA-17** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
s = "2025SANGSAN"
total = 0
word = ""
for ch in s:
    if "0" <= ch <= "9":
        total = total * 10 + int(ch)
    else:
        word = ch + word
print(total // 100, total % 100, word[:3])
```

**IF-11** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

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
    result = "".join(reversed(result))
print(result)
```

**IF-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
x = 4
log = ""
for step in range(6):
    if x % 3 == 0:
        x = x // 3
        log += "D"
    elif x % 2 == 0:
        x = x + 5
        log += "A"
    else:
        x = x * 2
        log += "M"
print(x, log)
```

**LP-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = 0
for i in range(10, 0, -3):
    s = s * 10 + i
print(s)
```

① 10741  
② 1074  
③ 22  
④ 10 7 4 1  
⑤ 107410  

**LP-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = ""
for i in range(1, 4):
    s = s + "*"
    print(s, end=" ")
```

① ***  
② *** ** *  
③ * * *  
④ * **  
⑤ * ** ***  

**LP-16** [최고 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
result = 1
i = 1
while i < 20:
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

**LI-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
num = [5, 10, 15, 20, 25]
num.pop(1)
num.insert(0, num[-1])
num.remove(25)
print(num)
```

① [25, 5, 15, 20]  
② [5, 10, 15, 20]  
③ [25, 5, 15, 20, 25]  
④ [5, 15, 20, 25]  
⑤ [5, 15, 20]  

**LI-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [1, 4, 2, 4, 3, 4]
a.remove(4)
a.remove(a[1])
print(a, a.count(4))
```

① [1, 2, 3, 4] 1  
② [1, 2, 4, 3] 1  
③ [1, 4, 3, 4] 3  
④ [1, 3, 4] 1  
⑤ [1, 4, 3, 4] 2  

**LI-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [10, 20, 30, 40, 50]
b = list(reversed(a))
print(b[1:3], a[0])
```

① [40, 30] 10  
② [20, 30] 10  
③ [40, 30] 50  
④ [30, 40] 10  
⑤ [40, 30, 20] 10  

**LI-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
word = ["P", "Y", "T", "H", "O", "N"]
word[1], word[4] = word[4], word[1]
print(word[0] + word[2] + word[4], word.index("Y"))
```

① PTO 4  
② PTY 1  
③ PTO 1  
④ PTY 4  
⑤ POY 4  

**LI-14** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
m = [[7, 2, 9], [4, 9, 1], [3, 8, 6]]
best = m[0][0]
r = 0
c = 0
for i in range(3):
    for j in range(3):
        if m[i][j] > best:
            best = m[i][j]
            r = i
            c = j
print(best, r, c)
```

**LI-15** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = [1, 2, 3, 4, 5, 6]
b = []
for i in range(len(a)):
    if i % 2 == 1:
        b.append(a[i])
for i in range(len(a)):
    if i % 2 == 0:
        b.append(a[i])
b[0] = b[-1] * 2
print(b)
```

**LI-16** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in range(3):
    for j in range(3):
        if i < j:
            m[i][j], m[j][i] = m[j][i], m[i][j]
print(m[0], m[2][0] + m[0][2])
```

**BF-01** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [3, 1, 2]
print(sorted(a)[0], a.sort(), a[0])
```

① 1 None 1  
② 1 None 3  
③ 1 [1, 2, 3] 1  
④ 3 None 1  
⑤ 1 1 1  

**BF-11** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
scores = [72, 95, 88, 64, 91]
a = scores[:]
a.sort(reverse=True)
top = a[:3]
print(top, sum(top) // len(top), scores[0])
```

**BF-15** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
data = [12, 5, 12, 7, 5, 12]
u = list(set(data))
u.sort(reverse=True)
result = []
for x in u:
    result.append(data.count(x))
print(result, u[result.index(min(result))])
```

**FN-04** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은? (단, return 문이 없는 함수를 호출한 결과 값은 None이다.)

```python
def show():
    print('A', end=' ')
x = show()
print(x)
```

① A  
② A None  
③ None  
④ A A  
⑤ 오류 발생  

**FN-11** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def rev(s):
    if len(s) == 0:
        return ""
    if s[0] in "AEIOU":
        return rev(s[1:])
    return rev(s[1:]) + s[0]
print(rev("CODE"))
```

① EDOC  
② CD  
③ DC  
④ ED  
⑤ DCEO  

**FN-12** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
v = 4
def calc(n):
    global v
    v = v * 2
    return n + v
a = calc(3)
b = calc(a)
print(a, b, v)
```

**FN-16** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
def count_up(n):
    acc = []
    def helper(k):
        if k > n:
            return len(acc)
        if k % 3 != 0:
            acc.append(k)
        return helper(k + 2)
    return helper(1), acc
print(count_up(10))
```

**DI-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': [1, 2], 'b': [3]}
d['b'].append(4)
d['c'] = []
for x in d['a']:
    d['c'].append(x)
for x in d['b']:
    d['c'].append(x * 10)
print(len(d['c']), d['c'][-1])
```

① 4 40  
② 4 4  
③ 3 40  
④ 4 30  
⑤ 2 40  

**DI-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = {1: 2, 2: 3, 3: 4, 'k': 5}
b = {3: 10, 4: 1}
a.update(b)
c = a.pop(2) * 2
total = 0
for k, v in a.items():
    if v % 2 == 0:
        total += v
print(total + c, len(a))
```

**DI-14** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
table = {'A': 'Z', 'B': 'X', 'C': 'U', 'D': 'M', 'E': 'T'}
plain = 'BAD CODE'
result = ''
for ch in plain:
    if ch in table:
        result += table[ch]
    else:
        result += ch
print(result)
```

