---
title: 정보 B형 최상위 사고력 재설계 — 작성 후보
created: 2026-09-12
author: 메인 루프
executor: Codex/OMX
execution_model: gpt-6-astra
execution_effort: medium
grade: proposal
subject_code: info
intended_use: practice
scope_confirmed: false
scope: full
set_id: null
round: 2
status: 검토필요 — 독립 감사·배포 미완료
---

# 정보 B형 — 최상위 사고력 재설계 작성 후보

> ⚠️ 범위 미확정 · 미배포 · 현재 25/25문항. 작성 슬롯 25개는 채웠으나 독립 검증·최고난도 판정 전입니다.
> 목표는 문항별 최상위+필수 사고력이며 **달성·정식 Tier는 미확정**입니다. 4점이라는 배점을 난도 근거로 쓰지 않습니다.
> 기존 2라운드의 재설계이며 기존 후보·감사·revision4를 보존합니다. 정식 세트ID는 발급하지 않습니다.
> 확인 원천은2025 정보 중간 유형과 학습지 Quiz입니다. 2024 정보 중간 자료 반영은 미확인입니다.

기존 슬롯 번호를 유지합니다. 각 문항 4점, 현재 작성 합계 100점이며 전체 목표는 25문항·100점입니다.
문제에 제시된 파이썬3 코드의 실행 의미를 사용합니다. 임의 입력 전수 열거가 아니라 답이 결정되는 과정을 쓰시오.
함수 사용은 학습지 근거이며 올해 공식 시험범위 확정을 의미하지 않습니다.

## 서답형

**1.** 분기 전환 기록만 남은 반복문의 최대 입력 (4점)

```python
def trace(a, b):
    steps = 0
    changes = 0
    previous = -1
    while a != b:
        if a > b:
            a -= b
            current = 0
        else:
            b -= a
            current = 1
        if previous != -1 and previous != current:
            changes += 1
        previous = current
        steps += 1
    return [a, steps, changes]
```

처음의 a,b는 양의 정수이며 trace(a,b)=[1,12,3]이다.
처음 두 수의 합 a+b의 최댓값과, 그 최댓값을 만드는 순서쌍 (a,b)를 모두 구하시오.
처음 입력에 별도의 상한은 없다. 가능한 입력 전체를 포괄하는 근거와 최대성의 근거를 제시하시오.
컴퓨터로 일정 범위의 입력을 검색한 결과만으로 풀이를 대신할 수 없다.

[IN-08 + IN-02 + IN-04 · Tier 미확정]

---

**2.** 잘라 붙여도 구별되는 문자열의 개수 (4점)

```python
def inspect(s):
    n = len(s)
    for i in range(n):
        if s[i] == s[(i+1)%n] and s[i] == s[(i+2)%n]:
            return 0
    for k in range(1, n+1):
        if s[k:] + s[:k] == s:
            return k
```

s는 'A' 여섯 개와 'B' 여섯 개로 이루어진 길이12의 문자열이다.
(1) inspect(s)=12인 서로 다른 문자열 s의 개수를 구하시오.
(2) (1)의 문자열 중 하나를 잘라 앞부분을 뒤로 옮기는 동작으로 서로 바꿀 수 있는 것끼리는 같은 묶음으로 센다.
이러한 묶음의 개수를 구하시오. 예를 들어 s[5:]+s[:5]는 s와 같은 묶음이다.
각 문항에서 중복·누락이 없다는 근거를 설명하시오. 실행 결과의 전수 목록만으로 풀이를 대신할 수 없다.

[IN-14 + IN-05 + IN-04 · Tier 미확정]

---

**3.** 정순과 역순에서 동시에 짧아지는 재귀 분할 (4점)

```python
def work(a):
    if len(a) <= 1:
        return 0
    left = []
    right = []
    for i in range(1, len(a)):
        if a[i] < a[0]:
            left.append(a[i])
        else:
            right.append(a[i])
    return len(a)-1 + work(left) + work(right)

def both(a):
    back = []
    for i in range(len(a)-1, -1, -1):
        back.append(a[i])
    return work(a) + work(back)
```

a에는 정수1부터8까지가 한 번씩 들어 있다.
(1) both(a)의 최솟값과 이를 만드는 a의 예를 하나 구하시오.
(2) (1)의 최솟값을 만드는 서로 다른 a의 개수를 구하시오.
두 방향의 재귀가 같은 입력의 순서를 공유한다는 점을 반영하여, 최소성과 개수의 근거를 설명하시오.
컴퓨터로8!개 입력을 실행한 표만으로 풀이를 대신할 수 없다.
⚠️ 재귀는 학습지 근거이며 올해 공식 시험범위는 미확정이다.

[IN-21 + IN-11 + IN-04 · Tier 미확정]

---

**4.** 겹친 열 검사를 통과하는 표의 전체 구조 (4점)

```python
def inspect(a):
    bad = 0
    for i in range(6):
        for j in range(i+1, 6):
            common = 0
            for k in range(6):
                if a[i][k] == 1 and a[j][k] == 1:
                    common += 1
            if common == 2:
                bad += 1
    return bad
```

a는 0과1만 들어 있는6행6열 리스트이고, 각 행과 각 열에는1이 정확히 두 개씩 있다.
inspect(a)=0인 서로 다른 a는 모두 몇 개인지 구하고, 조건을 만족하는 a를 하나 제시하시오.
행 번호와 열 번호는 고정되어 있으므로 행이나 열을 바꿔 실제 원소가 달라지면 다른 리스트이다.
원소12개를 독립적으로 배치한 것으로 세지 말고, 행·열 조건과 함수의 검사가 함께 강제하는 구조를 설명하시오.
컴퓨터 검색 결과만으로 풀이를 대신할 수 없다.

[IN-22 + IN-07 + IN-04 · Tier 미확정]

---

**5.** 사라진 리스트에서 삭제 순서를 복원하기 (4점)

```python
def inspect(a):
    b = []
    peak = 0
    empty = 0
    for x in a:
        if len(b) > 0 and b[-1] == x:
            del b[-1]
        else:
            b.append(x)
        if len(b) > peak:
            peak = len(b)
        if len(b) == 0:
            empty += 1
    return [len(b), peak, empty]
```

리스트 a에는 'A', 'B', 'C'가 각각 네 개씩 들어 있다.
inspect(a)가 [0, 2, 3]을 반환하는 서로 다른 a의 개수를 구하고, 그중 하나를 제시하시오.
같은 문자의 위치만 서로 바꾼 것은 같은 리스트이다. 조건을 만족하는 입력 전체를 빠짐없이 세는 근거를 설명하시오.
컴퓨터로 모든 입력을 검사한 결과만 제시해서는 안 된다.

[IN-11 + IN-09 + IN-06 · Tier 미확정]

---

**6.** 큰 값부터 빼는 규칙이 언제나 최적인가 (4점)

```python
def pay(n, b):
    used = 0
    while n > 0:
        if n >= b:
            n -= b
        elif n >= 7:
            n -= 7
        else:
            n -= 1
        used += 1
    return used
```

1, 7, b의 값을 가진 표를 각각 제한 없이 사용할 수 있다. b는 8 이상49 이하의 정수이다.
함수는 합계 n을 만드는 데 사용한 표의 수를 반환한다. n은0 이상의 정수이다.
모든 n에 대해 pay(n,b)가 가능한 표 수의 최솟값과 같아지는 b를 모두 구하시오.
그 밖의 각 b에 대해서는 규칙이 처음으로 최솟값을 놓치는 n을 b에 관한 식으로 나타내시오.
어떤 유한한 범위의 n에서 맞았다는 사실만으로 모든 n에 대한 결론을 내려서는 안 된다.

[IN-08 + IN-04 + IN-02 · Tier 미확정]

---

**7.** 승인과 환급을 함께 고려한 초기 재고 (4점)

```python
def run(stock, jobs):
    accepted = []
    for row in jobs:
        if stock >= row[1]:
            stock -= row[1]
            stock += row[2]
            accepted.append(row[0])
    return [stock, accepted]
```

작업은 E=["E",20,19], B=["B",17,15], C=["C",25,13],
A=["A",9,5], D=["D",8,4]이다. 각 행은 [이름, 승인에 필요한 재고, 승인 직후 환급량]이다.
다섯 작업을 각각 한 번씩 원하는 순서로 넣는다. 거절된 작업에는 환급이 없고 재시도도 없다.
다섯 작업이 모두 승인될 수 있는 가장 작은 0 이상의 정수 초기 재고와,
그 최소 초기 재고에서 모두 승인되는 작업 순서를 모두 구하시오.
최종 재고가 음수가 아니라는 것만으로 승인 가능성을 판단하지 마시오.

[IN-06 + IN-04 + IN-09 · Tier 미확정]

---

**8.** 최솟값이 같은 재귀 선택은 같은 방법인가 (4점)

```python
def plan(a):
    if len(a) == 2:
        return [0, 1]
    best = -1
    ways = 0
    for k in range(1, len(a)-1):
        left = plan(a[:k+1])
        right = plan(a[k:])
        value = left[0] + right[0] + a[0]*a[k]*a[-1]
        count = left[1]*right[1]
        if best == -1 or value < best:
            best = value
            ways = count
        elif value == best:
            ways += count
    return [best, ways]
```

t는 양의 정수이다. a=[2,t,2,2,t,4]일 때 plan(a)의 반환값을 모든 t에 대해 구하시오.
ways가 세는 서로 다른 선택이 무엇인지 설명하고, 반환값이 달라지는 경계에서 방법 수를 확인하시오.
여기서 같은 값을 가진 원소도 위치가 다르면 서로 다른 위치이다. 몇 개 t의 실행 결과만으로 전체를 추정해서는 안 된다.

[IN-21 + IN-10 + IN-04 · Tier 미확정]

---

**9.** 정답을 유지하면서 버려야 하는 승리 기록 (4점)

```python
def top_two(values):
    a = []
    for x in values:
        a.append([x, []])
    count = 0
    for turn in range(3):
        b = []
        for i in range(0, len(a), 2):
            count += 1
            if a[i][0] > a[i+1][0]:
                w, l = a[i], a[i+1]
            else:
                w, l = a[i+1], a[i]
            b.append([w[0], w[1]+l[1]+[l[0]]])  # 수정 대상
        a = b
    candidates = a[0][1]
    second = candidates[0]
    for x in candidates[1:]:
        count += 1
        if x > second:
            second = x
    return [a[0][0], second, count]
```

values에는 서로 다른 수 여덟 개가 들어 있다. count는 수의 대소를 직접 비교한 횟수만 센다.
원래 코드의 count를 구하고, 표시된 한 줄의 기록 결합식만 바꾸어 모든 입력에서
최댓값·두 번째 큰 값을 그대로 반환하면서 count를9로 줄이시오. 그때 보존하는 기록의 의미를 설명하시오.
또한 다른 비교 순서나 입력에 따라 달라지는 순서를 허용하더라도, 모든 입력에서8회 이하의 비교로
두 값을 알아내는 방법은 불가능함을 보이시오.
마지막 요구에서는 수의 크기를 알아내는 수단은 두 입력 원소의 대소 비교뿐이다.
원소의 실제 숫자를 추측하거나 차·합·자릿수 등의 별도 관측으로 비교를 대신할 수 없다.

[IN-11 + IN-04 + IN-07 · Tier 미확정]

---

**10.** 처음과 마지막의 순서가 강제하는 끊김 (4점)

```python
def inspect(s):
    first = []
    back = []
    same = 0
    for i in range(len(s)):
        if s[i] not in first:
            first.append(s[i])
        x = s[len(s)-1-i]
        if x not in back:
            back.append(x)
        if i > 0 and s[i] == s[i-1]:
            same += 1
    return [first, back, same]
```

문자열 s에는 A,B,C,D,E,F가 각각 세 번씩 들어 있다.
반환값의 첫 두 원소는 각각 ['A','B','C','D','E','F'], ['C','E','A','F','B','D']이다.
세 번째 원소가 가질 수 있는 최댓값과, 그 최댓값을 만드는 서로 다른 s의 개수를 구하시오.
가능한 최적 문자열을 모두 나타내는 규칙을 제시하고, 다른 최적 문자열이 빠지지 않았음을 설명하시오.

[IN-14 + IN-11 + IN-06 · Tier 미확정]

---

**11.** 개선한 배정 규칙이 실패하는 매개변수 (4점)

```python
def assign(x):
    jobs = [[4,7], [6,3], [5,x], [9,4]]
    load = [0,0]
    route = []
    for row in jobs:
        left = max(load[0]+row[0], load[1])
        right = max(load[0], load[1]+row[1])
        if left <= right:
            load[0] += row[0]
            route.append(0)
        else:
            load[1] += row[1]
            route.append(1)
    return [max(load), route]
```

x는 양의 정수이다. 각 작업은 장치 0 또는 장치 1 중 한 곳에서만 처리하며,
한 행의 두 수는 각각 그 장치에 작업을 배정할 때 증가하는 부하다.
다른 장치로 옮기거나 나누지 않는다. assign은 매번 그 작업까지 처리한 뒤의 최대 부하가 작은 쪽을 고른다.
최종 최대 부하를 최소화하는 배정은 중간 단계에서 더 큰 부하를 감수해도 된다.
assign(x)의 결과가 실제로 가능한 최솟값보다 커지는 모든 x와 그때의 차이를 구하시오.
나머지 모든 양의 정수 x에서는 왜 최적임도 설명하시오.

[IN-15 + IN-22 + IN-13 + IN-04 · Tier 미확정]

---

**12.** 두 번째로 큰 점수를 만드는 삭제 이력 (4점)

```python
def score(choices):
    a = [1,2,3,4,5,6,7,8]
    total = 0
    for j in choices:
        total += a[j]*a[j+1]
        del a[j]
        del a[j]
    return total
```

choices의 길이는4이고, 매 단계 j는 그때의 a에서 이웃한 두 원소를 가리키는 유효한 인덱스이다.
함수가 반환할 수 있는 서로 다른 점수를 큰 순서로 나열할 때 두 번째 점수와,
그 점수를 만드는 서로 다른 choices의 개수를 구하시오.
최적 삭제 이력을 모두 나타내는 규칙을 제시하시오. 같은 원소 쌍들을 지워도 순서가 다르면 다른 이력이다.

[IN-11 + IN-09 + IN-01 · Tier 미확정]

---

**13.** 겹친 구간 합과 검사값으로 원자료 복원 (4점)

```python
def report(a):
    windows = []
    for i in range(len(a)-2):
        windows.append(sum(a[i:i+3]))
    weighted = 0
    for i in range(len(a)):
        weighted += (i+1)*a[i]
    return [windows, sum(a), weighted % 5]
```

a는 길이 8이고 각 원소가 1 이상 6 이하인 정수 리스트이다.
report(a)는 [[8,10,8,13,11,12],27,3]이었다. 가능한 a를 모두 구하시오.
이어서 맨 마지막 관측값 3을 읽을 수 없었다면 후보가 몇 개인지 구하고,
검사값 하나가 그 후보들을 어떻게 구별하는지 설명하시오.
겹치는 구간을 각각 독립적인 세 원소라고 취급하지 마시오.

[IN-10 + IN-06 + IN-02 + IN-09 · Tier 미확정]

---

**14.** 가장 작은 둘을 고르는 것이 반드시 필요한가 (4점)

```python
def combine(choices):
    a = [1,2,3,4,5,6]
    total = 0
    for i, j in choices:
        value = a[i] + a[j]
        total += value
        del a[j]
        del a[i]
        a.append(value)
    return total
```

choices에는 인덱스 쌍이5개 들어 있다. 각 단계에서0≤i<j<len(a)를 만족하며, 마지막에 원소 하나가 남는다.
반환값의 최솟값을 구하고, 그 최솟값을 달성하는 실행에서 처음 고를 수 있는 원래 원소의 쌍을 모두 구하시오.
매번 가장 작은 두 값을 합치는 방법이 최솟값을 만든다는 주장과,
최솟값을 만들려면 반드시 처음 가장 작은 두 값을 골라야 한다는 주장을 구별하여 설명하시오.
유한한 실행 목록만 제시하지 말고, 첫 쌍을 고정한 뒤의 최소 비용을 확정할 수 있는 근거를 제시하시오.

[IN-11 + IN-09 + IN-06 · Tier 미확정]

---

**15.** 같은 시작 부분을 가진 부호는 반드시 충돌하는가 (4점)

```python
def ways(s, code):
    if s == '':
        return 1
    total = 0
    for w in code:
        if s[:len(w)] == w:
            total += ways(s[len(w):], code)
    return total
```

표 X의 code는 ['0001','000100','010001']이다.
ways(s,code)가2 이상인 가장 짧은 이진 문자열 s와 그 길이·반환값을 구하시오.
이후 세 번째 부호의 마지막 글자만 바꾼 표 Y=['0001','000100','010000']를 사용한다.
Y에서도 반환값이2 이상인 문자열이 있는지, 길이에 제한 없이 판정하시오.
부호 하나가 다른 부호의 시작 부분이라는 사실만으로 결론을 내려서는 안 된다.

[IN-14 + IN-21 + IN-04 · Tier 미확정]

---

**16.** 옮기지 않을 원소가 바꾸는 최소 이동 (4점)

```python
def arrange(keep, moves):
    a = [11,4,1,5,9,7,3,2,6,10,12,8]
    for i, j in moves:
        if a[i] == keep:
            return []
        value = a[i]
        del a[i]
        a.insert(j, value)
    return a
```

keep는1부터12까지의 수 중 하나이다. 각 이동에서 i는 삭제 전 유효한 인덱스이고,
j는 삭제 후 리스트에 삽입할 수 있는 위치이다. keep 값 자체를 삭제해서 옮기면 안 되지만,
다른 원소의 이동 때문에 keep의 인덱스가 바뀌는 것은 허용된다.
반환값을 [1,2,…,12]로 만드는 최소 이동 횟수를 모든 keep 값에 대해 구하시오.
각 경우 그 최소 횟수로 끝낼 때 한 번도 삭제 대상으로 선택하지 않은 원소들의 집합은 몇 가지인지도 구하시오.
이동 순서가 달라도 그 집합이 같으면 한 가지로 센다.

[IN-11 + IN-09 + IN-04 · Tier 미확정]

---

**17.** 행과 열을 뒤집어도 남는 최소 표시 (4점)

```python
def inspect(rows, cols):
    a = [[1,1,0,0,0],
         [0,1,1,0,0],
         [0,0,1,1,0],
         [0,0,0,1,1],
         [1,0,0,0,1]]
    for i in rows:
        for j in range(5):
            a[i][j] = 1-a[i][j]
    for j in cols:
        for i in range(5):
            a[i][j] = 1-a[i][j]
    total = 0
    for row in a:
        for x in row:
            total += x
    return total
```

rows와 cols에는0부터4까지의 인덱스를 원하는 만큼 넣을 수 있으며 중복도 허용된다.
반환값의 최솟값을 구하시오. 그 최솟값을 달성하는 입력 중 len(rows)+len(cols)의 최솟값과,
그때 선택해야 하는 행·열의 모든 조합도 구하시오. 리스트 안의 나열 순서만 다른 것은 같은 조합으로 센다.

[IN-22 + IN-11 + IN-06 · Tier 미확정]

---

**18.** 두 시작점의 방문 요약으로 점프표 복원 (4점)

```python
def walk(a, start):
    i = start
    count = 0
    total = 0
    while i < len(a):
        count += 1
        total += i
        i += a[i]
    return [count, total, i]
```

a는 길이 10이며 1이 다섯 개, 2가 다섯 개 들어 있다.
walk(a,0)=[7,35,10], walk(a,1)=[6,33,10]이다.
두 실행은 같은 a를 읽으며 a를 변경하지 않는다. 가능한 a를 모두 구하시오.
각 실행의 방문 목록을 먼저 구하고, 두 실행이 같은 인덱스를 방문하면 이후에는 같은 경로를 따른다는 점과,
한쪽 실행이 방문하지 않은 칸도 다른 실행에서 쓰일 수 있다는 점을 반영하시오.
total은 점프값의 합이 아니라 방문한 인덱스의 합이다.

[IN-08 + IN-09 + IN-06 · Tier 미확정]

---

**19.** 전체가 최적이면 모든 부분도 최적인가 (4점)

```python
left  = [1,-1,-2,4,-4,-6,-7]
right = [3, 2,-3,5,-5, 6,-8]

def need(i, order):
    if i < 0:
        return 1
    p, q = left[i], right[i]
    if order[i] == 1:
        p, q = q, p
    x = need(p, order)
    y = need(q, order)
    if x > y+1:
        return x
    return y+1
```

order는0과1로 이루어진 길이7의 리스트이다.
need(0,order)의 최솟값과 그 값을 만드는 order의 개수를 구하시오.
이어서 “need(0,order)가 최소라면 같은 order에서 need(5,order)도 가능한 최소여야 한다”를 판정하시오.
그 주장이 거짓이라면 이를 반박하는 order는 모두 몇 개인지도 구하시오.
각 호출의 두 하위 값이 결합되는 방식을 근거로 전체 경우를 설명하시오.

[IN-21 + IN-09 + IN-04 · Tier 미확정]

---

**20.** 응답 비용이 다른 탐색의 첫 질문 (4점)

```python
def cover(t, e):
    if t < 2 or e == 0:
        return 1
    return cover(t-2, e-1) + cover(t-1, e)
```

비밀 정수 N은0 이상1000 이하이다. 정수 k를 골라 “N<k인가?”를 물을 수 있다.
참 응답의 비용은2, 거짓 응답의 비용은1이며, 어떤 N에서도 참 응답은 총3번을 넘겨서는 안 된다.
다음 질문은 이전 응답에 따라 바꿔도 된다. 가능한 N이 하나로 정해지면 질문 없이 끝낸다.
모든 N을 반드시 알아내는 방법 중 최악의 누적 비용의 최솟값을 구하시오.
그 비용 한계를 지키는 방법에서 맨 처음 물을 수 있는 k를 모두 구하시오.
위 함수가 무엇을 세는지와 그 반환값이 탐색 가능성을 정확하게 나타내는 이유를 설명하시오.

[IN-21 + IN-04 + IN-01 · Tier 미확정]

---

**21.** 겹침을 가장 많이 고르면 전체도 가장 짧은가 (4점)

```python
def assemble(order):
    parts = ['AACA','BABC','ABCC','CBBB','CACB','AABA']
    s = parts[order[0]]
    for j in order[1:]:
        w = parts[j]
        best = 0
        for k in range(1,5):
            if s[-k:] == w[:k]:
                best = k
        s += w[best:]
    return s
```

order는0부터5까지를 한 번씩 사용한 리스트이고 order[0]=0이다.
반환 문자열의 길이 최솟값과, 그 길이를 달성하는 모든 order 및 반환 문자열을 구하시오.
현재 가장 많이 겹치는 조각을 바로 다음에 고르는 규칙을 쓰면 항상 최적인지도 이 자료에서 판정하시오.
120개 순서를 모두 실행한 표 대신, 더 짧은 결과와 다른 최적 순서가 불가능한 근거를 제시하시오.

[IN-14 + IN-07 + IN-04 · Tier 미확정]

---

**22.** 최댓값도 최솟값도 지운 관측으로 순서 복원 (4점)

```python
def inspect(a):
    out = []
    for i in range(6):
        low = a[i]
        high = a[i]
        for j in range(i+1, i+3):
            if a[j] < low:
                low = a[j]
            if a[j] > high:
                high = a[j]
        out.append(high-low)
    return out
```

a는1부터8까지를 한 번씩 사용하는 길이8의 리스트이다.
inspect(a)=[5,7,7,6,5,3]일 때 가능한 a의 개수와, 그 모든 a를 만드는 규칙을 구하시오.
최댓값·최솟값 자체가 아닌 차만 주어졌다는 점을 반영하여, 누락과 중복이 없음을 설명하시오.

[IN-07 + IN-09 + IN-04 · Tier 미확정]

---

**23.** 오류를 막는 조건 순서와 최소 시험 자료 (4점)

```python
def check(a):
    return (len(a) > 0 and
            len(a) > 2 and
            len(a[0]) > 0 and
            len(a[2]) > 0 and
            a[0][0] > 0 and
            a[2][0] > 0)
```

a는 각 행이 정수 리스트인2차원 리스트이며 행 수·각 행 길이는0도 가능하다.
위 여섯 조건을 순서대로 G,H,I,J,K,L이라 부른다. 각 조건을 정확히 한 번씩 쓰되 and로 잇는 순서만 바꾼다.
and는 왼쪽부터 평가하여 False가 나오면 뒤를 평가하지 않는다.
모든 허용 a에서 실행 오류가 나지 않는 조건 순서는 몇 개인가?
또한 몇 개의 시험 입력 a를 미리 정해 모든 순서에 같은 시험들을 적용하려 한다.
“모든 시험에서 오류가 없으면 모든 허용 a에서도 오류가 없다”를 보장하는 시험 입력의 최소 개수를 구하고,
그 최소 개수의 실제 입력들을 제시하시오. 오류 여부만을 시험 결과로 사용한다.

[IN-03 + IN-23 + IN-15 · Tier 미확정]

---

**24.** 두 번 거친 기록과 질문 순서의 정보 차이 (4점)

```python
def twice(a):
    b = [[0,0,0,0,0,0] for i in range(6)]
    for i in range(6):
        for j in range(6):
            for k in range(6):
                b[i][j] += a[i][k]*a[k][j]
    return b
```

a는0과1로 이루어진6행6열 리스트이다. a[i][i]=0, a[i][j]=a[j][i]이고 각 행의1은 정확히 두 개이다.
twice(a)의 반환값은 다음과 같다.
[[2,1,1,0,0,0],[1,2,1,0,0,0],[1,1,2,0,0,0],
 [0,0,0,2,1,1],[0,0,0,1,2,1],[0,0,0,1,1,2]]
가능한 a를 모두 나타내는 규칙과 그 개수를 구하시오.
이제 a[i][j] 한 칸의 값을 직접 묻는 질문으로 실제 a 하나를 알아내려 한다.
이전 답에 따라 다음 칸을 바꿀 때의 최소 최악 질문 수와, 모든 질문 칸을 미리 고정할 때의 최소 질문 수를 각각 구하시오.

[IN-22 + IN-07 + IN-04 · Tier 미확정]

---

**25.** 재귀를 짧은 검사로 바꾸어도 같은가 (4점)

```python
def win(a):
    if a == [0,0,0,0]:
        return False
    for i in range(4):
        for k in range(a[i]):
            b = a[:]
            b[i] = k
            if not win(b):
                return True
    return False

def fast(a):
    for p in [1,2,4,8]:
        count = 0
        for x in a:
            count += (x//p)%2
        if count%2 == 1:
            return True
    return False
```

a는0 이상15 이하의 정수 네 개로 이루어진다.
모든 허용 a에서 win(a)와 fast(a)가 같은 값을 반환하는지 증명하거나 반례를 제시하시오.
그 판정을 이용하여, 네 원소가 모두 양수이고 서로 다르며 합이30인 a 중 win(a)가 False인 리스트의 개수를 구하시오.
원소 순서가 다르면 다른 리스트이다. 전 입력 실행 결과만으로 두 함수의 동치를 주장할 수 없다.
0~15의 정수는 x=b₀+2b₁+4b₂+8b₃, bᵢ∈{0,1}로 유일하게 표현되며 (x//2**i)%2=bᵢ이다.

[IN-21 + IN-07 + IN-01 · Tier 미확정]
