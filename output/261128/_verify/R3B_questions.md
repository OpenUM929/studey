# 재풀이 묶음 R3B — 문제만 (1차 맹목 풀이 지적 반영 후 내용이 바뀐 문항)

**VA-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
q = 47 // 5
r = 47 % 5
print(q * 5 + r == 47, q - r)
```

① False 7  
② True 9  
③ 9 2  
④ True 11  
⑤ True 7  

**VA-11** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = "5"
b = int(a + a) + int(a)
print(b)
```

① 10  
② 15  
③ 55  
④ 60  
⑤ 555  

**LP-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = 0
c = 0
for i in range(1, 20):
    if i % 4 == 0:
        continue
    if s > 20:
        break
    s += i
    c += 1
print(s, c)
```

① 17 5  
② 24 7  
③ 24 6  
④ 33 7  
⑤ 20 6  

**LP-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 27
c = 0
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n - 1
    c += 1
print(c)
```

① 5  
② 6  
③ 7  
④ 8  
⑤ 27  

**LP-07** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 40725
z = 0
m = 0
while n > 0:
    d = n % 10
    if d == 0:
        z += 1
    if d > m:
        m = d
    n //= 10
print(z, m)
```

① 0 7  
② 1 7  
③ 1 5  
④ 2 7  
⑤ 1 4  

**LP-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
n = 0
s = 0
while s < 20:
    n += 1
    if n % 3 == 0:
        continue
    s += n
print(n, s)
```

① 7 19  
② 8 19  
③ 9 27  
④ 8 36  
⑤ 8 27  

**LP-10** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
c = 0
for i in range(1, 5):
    for j in range(1, 5):
        if i * j > 6:
            break
        c += 1
print(c)
```

① 7  
② 9  
③ 10  
④ 12  
⑤ 16  

**LP-11** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
n = 2025
r = 0
while n > 0:
    r = r * 10 + n % 10
    n //= 10
print(r)
```

**LP-12** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
s = 0
for i in range(4):
    for j in range(4):
        if i == j:
            continue
        if j < i:
            s -= 1
        else:
            s += j
print(s)
```

① 6  
② 8  
③ 10  
④ 12  
⑤ 14  

**LP-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
n = 7
seen = []
while seen.count(n) == 0:
    seen.append(n)
    n = (n * n + 1) % 10
print(len(seen), n)
```

**LP-14** [심화 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
count = 0
for i in range(1, 6):
    for j in range(1, 6):
        if i < j and (i * j) % 4 == 0:
            count += 1
print(count)
```

**LI-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [4, 8, 15, 16, 23]
i = len(a) // 2
print(a[i], a[-i])
```

① 15 8  
② 8 16  
③ 16 15  
④ 15 16  
⑤ 15 23  

**LI-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
m = [[1, 2, 3], [4, 5, 6]]
print(m[-1][0] + m[0][-1], len(m[1]))
```

① 7 2  
② 5 3  
③ 7 3  
④ 9 3  
⑤ 7 6  

**BF-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [5, 7, 5, 9, 7]
print(a.index(max(a)), a.count(min(a)))
```

① 9 5  
② 2 3  
③ 3 2  
④ 3 1  
⑤ 4 2  

**BF-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
for i, x in enumerate(reversed([5, 7, 9])):
    print(i * x, end=' ')
```

① 0 7 18  
② 5 14 27  
③ 9 14 15  
④ 0 9 14  
⑤ 0 7 10  

**BF-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [10, 20, 30, 40]
a.pop(a.index(30))
a.append(a.pop(0))
print(a)
```

① [10, 20, 40]  
② [20, 40, 10]  
③ [40, 10, 20]  
④ [20, 30, 40, 10]  
⑤ [20, 40]  

**BF-10** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
a = [4, 7, 1, 9, 3]
print(max(a) - min(a), sum(a) // len(a), len(a) % 2)
```

① 8 4 1  
② 8 4.8 1  
③ 10 4 1  
④ 8 5 1  
⑤ 8 4 0  

**FN-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def area(w, h):
    return w * h // 2
print(area(6, 4) + area(5, 3))
```

① 12  
② 19  
③ 19.5  
④ 20  
⑤ 27  

**FN-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def f(x):
    return x * 2 + 1
print(f(f(2)))
```

① 5  
② 9  
③ 10  
④ 11  
⑤ 13  

**FN-04** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def show(n):
    print(n, end=' ')
    return n * 2
x = show(3) + show(4)
print(x)
```

① 14  
② 3 4 14  
③ 3 4 7  
④ 6 8 14  
⑤ 3 4  

**FN-05** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
x = 7
def func(x):
    x = x + 3
    return x
x = func(x) * 2
print(x)
```

① 7  
② 10  
③ 14  
④ 17  
⑤ 20  

**FN-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
score = 10
def add(n):
    global score
    score += n
    return score
def reset():
    score = 0
add(5)
reset()
print(add(1))
```

① 1  
② 6  
③ 11  
④ 15  
⑤ 16  

**FN-07** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def abc(n):
    if n == 1:
        return 1
    if n % 2 == 0:
        return abc(n // 2) + 1
    return abc(n - 1) * 2
print(abc(6))
```

① 3  
② 4  
③ 5  
④ 6  
⑤ 8  

**FN-08** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def count(n):
    if n == 0:
        return 0
    return count(n // 10) + 1
print(count(4096))
```

① 0  
② 3  
③ 4  
④ 5  
⑤ 19  

**FN-09** [심화 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
def g(n):
    if n < 10:
        return n
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return g(s)
print(g(98765))
```

① 5  
② 8  
③ 9  
④ 35  
⑤ 98765  

**FN-12** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
v = 1
def calc(n):
    global v
    if n % 2 == 0:
        v = v + n
    else:
        v = v * n
    return v
total = 0
for k in range(1, 5):
    total += calc(k)
print(total, v)
```

**FN-13** [최고 · 단답형] 파이썬 코드의 출력 결과를 쓰시오.

```python
def func(n):
    if n <= 0:
        return
    print(n, end='')
    func(n - 2)
    func(n - 3)
func(5)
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
    return helper(1)
r = count_up(8)
print(r)
```

**DI-01** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
score = {'하준': 90, '서연': 85}
score['하준'] = score['서연'] + 10
print(score['하준'] - score['서연'], len(score))
```

① 5 2  
② 10 3  
③ 95 2  
④ 10 2  
⑤ 0 2  

**DI-02** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {}
d['a'] = 1
d['b'] = d['a'] + 1
d['a'] = d['b'] * 3
print(d)
```

① {'a': 1, 'b': 2}  
② {'a': 3, 'b': 2}  
③ {'a': 6, 'b': 6}  
④ {'b': 2, 'a': 6}  
⑤ {'a': 6, 'b': 2}  

**DI-03** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'x': 1, 'y': 2}
print('x' in d, 2 in d.values(), 'z' in d.keys())
```

① True True False  
② True False False  
③ False True False  
④ True True True  
⑤ x 2 z  

**DI-04** [기본 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'a': 3, 'b': 5, 'c': 2}
print(len(d) * min(d.values()))
```

① 3  
② 6  
③ 9  
④ 10  
⑤ 15  

**DI-06** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'pen': 3, 'cup': 5, 'bag': 1}
x = d.pop('cup') + d.pop('bag')
d['sum'] = x
print(d)
```

① {'pen': 3, 'cup': 5, 'bag': 1, 'sum': 6}  
② {'pen': 3, 'sum': 'cupbag'}  
③ {'sum': 6, 'pen': 3}  
④ {'pen': 3}  
⑤ {'pen': 3, 'sum': 6}  

**DI-09** [표준 · 선택형] 파이썬 코드의 출력 결과로 가장 적절한 것은?

```python
d = {'x': 1}
key = 'y'
if key in d:
    print(d[key])
else:
    d[key] = 0
    print(d)
```

① 오류 발생  
② 1  
③ {'x': 1, 'y': 0}  
④ {'x': 1}  
⑤ {'y': 0}  

