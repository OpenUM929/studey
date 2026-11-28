# 맹목 풀이 묶음 S5 — 문제만 (BF·FN·DI)

> 정답·해설 없음. 각 문항을 먼저 스스로 풀어 답을 확정한 뒤에만 대조 파일을 연다.

## BF. 내장 함수·메서드 16종 — len·index·count·sorted·sort·set·abs·divmod·enumerate·reversed·sum·max·min·append·pop·in
> 근거 자료: 학습 사이트 '생각상자'(16종 + pop(i)·sort(reverse=True)·reverse()) · 2025 중간 선택 5·14 · 2025 기말 선택 5

**BF-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [3, 1, 2]
print(sorted(a)[0], a.sort(), a[0])
```

① 1 None 1  
② 1 None 3  
③ 1 [1, 2, 3] 1  
④ 3 None 1  
⑤ 1 1 1  

**BF-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(divmod(17, 5))
```

① (2, 3)  
② (3, 2)  
③ 3.4  
④ (3, 2.0)  
⑤ 3 2  

**BF-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [5, 7, 5, 9, 7]
print(a.index(7), a.count(5))
```

① 4 2  
② 1 1  
③ 2 2  
④ 1 3  
⑤ 1 2  

**BF-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
print(len(set([3, 1, 3, 2, 1])))
```

① 1  
② 2  
③ 3  
④ 5  
⑤ 6  

**BF-05** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = ['a', 'b', 'c']
print('b' in a, 3 in [1, 2])
```

① False True  
② True True  
③ True False  
④ 1 False  
⑤ b False  

**BF-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [3, 1, 2]
b = list(reversed(a))
c = sorted(a)
print(a, b, c)
```

① [2, 1, 3] [2, 1, 3] [1, 2, 3]  
② [1, 2, 3] [2, 1, 3] [1, 2, 3]  
③ [3, 1, 2] [3, 2, 1] [1, 2, 3]  
④ [3, 1, 2] [1, 2, 3] [1, 2, 3]  
⑤ [3, 1, 2] [2, 1, 3] [1, 2, 3]  

**BF-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
for i, x in enumerate(['p', 'y', 't', 'h', 'o', 'n']):
    if i % 2 == 0:
        print(x, end='')
```

① yhn  
② python  
③ pt  
④ pto  
⑤ 0 2 4  

**BF-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [10, 20, 30, 40]
x = a.pop(1)
y = a.pop()
print(x + y, a)
```

① 50 [20, 30]  
② 60 [10, 30]  
③ 70 [10, 20]  
④ 60 [10, 30, 40]  
⑤ 30 [10, 40]  

**BF-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [-7, 3, -2, 5]
print(max(a) - min(a), abs(min(a)))
```

① 12 7  
② -2 7  
③ 12 -7  
④ 8 7  
⑤ 12 2  

**BF-10** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [5, 9, 8, 1, 10]
print(max(a) + min(a) * len(a) - sum(a) // 11)
```

① 2  
② 12  
③ 14  
④ 18  
⑤ 48  

**BF-11** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
scores = [72, 95, 88, 64, 91]
top = sorted(scores, reverse=True)[:3]
print(top, sum(top) // len(top))
```

**BF-12** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = [4, 1, 4, 3, 1, 4]
s = sorted(set(a))
print(s, a.count(max(a)), a.index(min(a)))
```

**BF-13** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [2, 7, 4]
a.reverse()
a.append(len(a))
b = sorted(a)
print(a, b[-1] - b[0])
```

① [4, 7, 2, 3] 7  
② [3, 2, 7, 4] 5  
③ [4, 7, 2, 3] 5  
④ [2, 7, 4, 3] 5  
⑤ [4, 7, 2] 5  

**BF-14** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = [3, 8, 2, 8, 5]
b = sorted(a)
a.sort(reverse=True)
c = a.pop()
print(a, b[c], a.index(8))
```

**BF-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
data = [12, 5, 12, 7, 5, 12]
result = []
for x in sorted(set(data), reverse=True):
    result.append(data.count(x))
print(result, sum(result) == len(data))
```

## FN. 함수 — 정의·호출·반환값·지역/전역 변수·재귀 함수
> 근거 자료: 2025 기말 선택 1·8·10·13·14·17, 단답 2·4·6 · 학습지① p.03–10(함수, 지역/전역, 재귀 4종, Quiz 1~14)

**FN-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def mul(a, b):
    return a * b
print(mul(4, 5) - mul(2, 3))
```

① 6  
② 14  
③ 17  
④ 20  
⑤ 26  

**FN-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def f(x):
    y = 2 * x + 1
    return y
print(f(3) + f(0))
```

① 1  
② 6  
③ 7  
④ 8  
⑤ 10  

**FN-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def hello():
    print('hi', end=' ')
for i in range(3):
    hello()
```

① hi  
② hi hi  
③ hihihi  
④ 3  
⑤ hi hi hi  

**FN-04** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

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

**FN-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 7
def func(x):
    x = x + 3
    return x * 2
a = func(x)
print(a, x)
```

① 20 7  
② 20 10  
③ 14 7  
④ 20 20  
⑤ 10 7  

**FN-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
score = 10
def change():
    global score
    score = score * 3
    return score - 5
r = change()
print(score, r)
```

① 10 25  
② 30 5  
③ 10 5  
④ 30 25  
⑤ 25 30  

**FN-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def abc(n):
    if n == 1:
        return 2
    return n * abc(n - 1)
print(abc(4))
```

① 10  
② 12  
③ 24  
④ 48  
⑤ 96  

**FN-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)
print(power(2, 5))
```

① 10  
② 16  
③ 25  
④ 32  
⑤ 64  

**FN-09** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def g(n):
    if n < 10:
        return n
    return g(n // 10) + n % 10
print(g(2025))
```

① 5  
② 7  
③ 9  
④ 11  
⑤ 2025  

**FN-10** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def f(x):
    s = 0
    for n in x:
        if n % 3 == 0:
            s += n
    return s
def g(x):
    return f(x) * 2 - len(x)
print(g([3, 4, 6, 9, 10]))
```

① 18  
② 26  
③ 31  
④ 36  
⑤ 41  

**FN-11** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def rev(s):
    if len(s) <= 1:
        return s
    return rev(s[1:]) + s[0]
print(rev("CODE"))
```

① CODE  
② ODEC  
③ EDOC  
④ EDO  
⑤ DOCE  

**FN-12** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
v = 4
def calc(n):
    global v
    v = v * 2
    n = n + v
    return n
print(calc(3) + v, v)
```

**FN-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
def func(n):
    if n <= 0:
        return
    func(n - 1)
    print(n, end='')
    func(n - 2)
func(3)
```

**FN-14** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
count = 0
def f(n):
    global count
    count += 1
    if n <= 1:
        return n
    if n % 2 == 0:
        return f(n // 2) + f(n - 1)
    return f(n - 2) * 2
print(f(8), count)
```

**FN-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
def list_sum(lst):
    if len(lst) == 0:
        return 0
    if lst[0] % 2 == 1:
        return lst[0] + list_sum(lst[1:])
    return list_sum(lst[1:]) - lst[0]
print(list_sum([3, 4, 5, 6]))
```

**FN-16** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
def count_up(n):
    acc = []
    def helper(k):
        if k > n:
            return acc
        if k % 2 == 0:
            acc.append(k)
        return helper(k + 1)
    return helper(1)
print(count_up(7))
```

## DI. 딕셔너리 — 생성·조회·추가·수정·삭제·keys/values/items·in·update·pop
> 근거 자료: 2025 기말 선택 11·15, 단답 1·3 · 학습 사이트 '딕셔너리 퀴즈'(키와 값, 조회, 순서 유지·위치 번호 조회 불가, keys·values·items, in은 키 확인, 추가·수정, update, pop(키))

**DI-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
score = {'하준': 90, '서연': 85}
print(score['서연'] + 10)
```

① 100  
② 85  
③ 서연10  
④ 95  
⑤ 오류 발생  

**DI-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': 1, 'b': 2}
d['c'] = 3
d['a'] = 10
print(d, len(d))
```

① {'a': 1, 'b': 2, 'c': 3} 3  
② {'a': 10, 'b': 2, 'c': 3} 6  
③ {'a': 10, 'b': 2, 'c': 3} 3  
④ {'b': 2, 'c': 3, 'a': 10} 3  
⑤ {'a': 1, 'a': 10, 'b': 2, 'c': 3} 4  

**DI-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'x': 1, 'y': 2}
print(1 in d, 'x' in d)
```

① True True  
② False True  
③ True False  
④ False False  
⑤ 1 x  

**DI-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': 3, 'b': 5, 'c': 2}
print(sum(d.values()) * 2)
```

① 20  
② 10  
③ abc  
④ 6  
⑤ 오류 발생  

**DI-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': 1, 'b': 2}
d.update({'b': 20, 'c': 30})
print(d)
```

① {'a': 1, 'b': 2, 'c': 30}  
② {'a': 1, 'b': 2, 'b': 20, 'c': 30}  
③ {'b': 20, 'c': 30}  
④ {'a': 1, 'b': 22, 'c': 30}  
⑤ {'a': 1, 'b': 20, 'c': 30}  

**DI-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'pen': 3, 'cup': 5, 'bag': 1}
x = d.pop('cup')
print(x, d)
```

① cup {'pen': 3, 'bag': 1}  
② 5 {'pen': 3, 'cup': 5, 'bag': 1}  
③ 1 {'pen': 3, 'cup': 5}  
④ ('cup', 5) {'pen': 3, 'bag': 1}  
⑤ 5 {'pen': 3, 'bag': 1}  

**DI-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'kor': 80, 'eng': 95, 'math': 70}
total = 0
for k, v in d.items():
    if v >= 80:
        total += v
print(total)
```

① 80  
② 95  
③ 165  
④ 175  
⑤ 245  

**DI-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {3: 'c', 1: 'a', 2: 'b'}
print(list(d.keys()), d[1])
```

① [1, 2, 3] a  
② [3, 1, 2] c  
③ ['c', 'a', 'b'] a  
④ [3, 1, 2] a  
⑤ [3, 1, 2] 'a'  

**DI-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'x': 1}
print(d['y'])
```

① None  
② 0  
③ 오류 발생  
④ y  
⑤ 1  

**DI-10** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
d = {}
for ch in "banana":
    if ch in d:
        d[ch] += 1
    else:
        d[ch] = 1
print(d)
```

**DI-11** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
stock = {'apple': 5, 'pear': 0, 'kiwi': 7}
for k in list(stock.keys()):
    if stock[k] == 0:
        stock.pop(k)
stock['kiwi'] -= 2
print(stock, sum(stock.values()))
```

① {'apple': 5, 'pear': 0, 'kiwi': 5} 10  
② {'apple': 5, 'kiwi': 5} 10  
③ {'apple': 5, 'kiwi': 7} 12  
④ {'apple': 5, 'kiwi': 5} 12  
⑤ {'kiwi': 5} 5  

**DI-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': [1, 2], 'b': [3]}
d['b'].append(4)
d['c'] = d['a'] + d['b']
print(len(d['c']), d['c'][-1])
```

① 4 4  
② 3 4  
③ 4 3  
④ 2 2  
⑤ 3 3  

**DI-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
a = {1: 2, 2: 3, 3: 4, 'k': 5}
b = {3: 10, 4: 1}
a.update(b)
c = a.pop(2) * 2
print(sum(a.values()) + c)
```

**DI-14** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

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

**DI-15** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
votes = ['kim', 'lee', 'kim', 'park', 'lee', 'kim', 'park', 'lee']
d = {}
for v in votes:
    if v in d:
        d[v] += 1
    else:
        d[v] = 1
best = ''
for k, v in d.items():
    if best == '' or v > d[best]:
        best = k
print(best, d[best])
```

