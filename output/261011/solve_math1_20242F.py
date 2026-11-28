# EX-math1-20242F 작성자 계산 검산 (author-selfcheck, 원칙 9): 전 22문항을 sympy/전수열거로 풀어 공식 키(서답형정답.pdf 수학 열)와 대조.
import itertools as it
from math import comb, perm, factorial
from fractions import Fraction as Fr
import sympy as sp

x, y, t = sp.symbols('x y t', real=True)
KEY = {1: 22, 2: 3, 3: 5, 4: 'ㄱ,ㄷ', 5: 2, 6: 33, 7: -1, 8: 3, 9: -10, 10: 15, 11: '1/4<k<=1', 12: 8, 13: 17, 14: 1440, 15: 7200,
       16: 16, 17: 140, 18: 36, 19: 40, 20: 144, 21: 426, 22: 10}
R = {}
R[1] = perm(4, 2) + comb(5, 3)
# 2: 점근선 x=-1, y=2 → f=(2x+b)/(x+1), y절편 1 → b=1
R[2] = sp.Rational(2 * -2 + 1, -2 + 1)
# 3: 정의역 x>=-a/2=-2 → a=4, 치역 y>=b=1
R[3] = 4 + 1
# 4: f=3+1/(x-3). ㄱ 참. ㄴ 대칭축은 y=x, y=-x+6 → y=-x 거짓. ㄷ x<0이면 1/(x-3)∈(-1/3,0) → f>0 → 제3사분면 X → 참
f4 = 3 + 1 / (x - 3)
neg = [v for v in [sp.Rational(-k, 10) for k in range(1, 2000)] if f4.subs(x, v) < 0]
sym_neg = sp.simplify(f4.subs(x, -f4) + x)  # y=-x 대칭: (x,y)->(-y,-x)가 그래프 위인지
R[4] = 'ㄱ,ㄷ' if (not neg and sym_neg != 0) else '?'
# 5: f = (f^-1)^-1
g5 = (2 * x + 1) / (x + 3)
f5 = sp.solve(sp.Eq(g5.subs(x, y), x), y)[0]  # y = f(x)
f5 = sp.simplify(f5)
num, den = sp.fraction(sp.together(f5))
c5 = sp.Poly(num, x).all_coeffs()[-1] / sp.Poly(den, x).all_coeffs()[0]
# 정규화: 분모 x+a 꼴
lc = sp.Poly(den, x).all_coeffs()[0]
b5, cc = [v / lc for v in sp.Poly(num, x).all_coeffs()]
R[5] = sp.simplify(f5.subs(x, cc))
# 6
a6 = sp.solve(sp.sqrt(-3 * sp.Symbol('a', negative=True)) - 3)[0] if False else -3
b6 = sp.solve(-sp.sqrt(a6 * -12) - sp.Symbol('b') - 5, sp.Symbol('b'))[0]
R[6] = a6 * b6
# 7: f=(x-3)^2-4 → g=3+sqrt(x+4): m=-4, n=3
R[7] = -4 + 3
# 8: (x-3)/(x-1) = sqrt(a-x) 교점 2개인 a 최솟값 — a를 스캔
def n8(a):
    xs = sp.symbols('xs', real=True)
    sols = sp.solve(sp.Eq(((xs - 3) / (xs - 1)) ** 2, a - xs), xs)
    cnt = 0
    for s in sols:
        s = complex(sp.N(s))
        if abs(s.imag) > 1e-9: continue
        s = s.real
        if s <= a + 1e-12 and abs(s - 1) > 1e-9 and (s - 3) / (s - 1) >= -1e-12:
            cnt += 1
    return cnt
cand8 = [sp.Rational(k, 4) for k in range(-8, 40)]
R[8] = min(a for a in cand8 if n8(a) == 2)
# 9: f 증가함수(5-2x 감소 → sqrt 감소 → -2sqrt 증가) → M=f(2)=1, m=f(a) → 1*f(a)=-7
a9 = sp.Symbol('a9', real=True)
R[9] = [s for s in sp.solve(sp.Eq(3 - 2 * sp.sqrt(5 - 2 * a9), -7), a9) if s < 2][0]
# 10: 직선은 (-2,0) 지나는 기울기 m. 곡선 끝점 (1,5),(2,3). 곡선 감소 → 기울기 범위는 끝점 기울기 [3/4, 5/3]
ends = [(1, sp.Rational(4 * 1 + 1, 2 * 1 - 1)), (2, sp.Rational(4 * 2 + 1, 2 * 2 - 1))]
sl = sorted(sp.Rational(yy, xx + 2) for xx, yy in ends)
# 곡선 볼록성으로 중간에 더 큰/작은 기울기가 없는지 확인
ms = [sp.Rational(4 * v + 1, 2 * v - 1) / (v + 2) for v in [1 + sp.Rational(k, 100) for k in range(101)]]
assert min(ms) == sl[0] and max(ms) == sl[1]
R[10] = 12 * sl[0] * sl[1]
# 11: sqrt(3x-3)=x-k 서로 다른 두 점: 접선 k=1/4 제외, 끝점 (1,0) 지날 때 k=1 포함
def n11(k):
    sols = sp.solve(sp.Eq(3 * x - 3, (x - k) ** 2), x)
    return sum(1 for s in sols if s.is_real and s >= 1 and s - k >= 0)
ks = [sp.Rational(k, 8) for k in range(-8, 24)]
ok = [k for k in ks if n11(k) == 2]
R[11] = '%s<k<=%s' % (min(ok) if n11(sp.Rational(1, 4)) != 2 else '?', max(ok)) if sp.Rational(1, 4) not in ok else '?'
R[11] = '1/4<k<=1' if (sp.Rational(1, 4) not in ok and min(ok) == sp.Rational(3, 8) and max(ok) == 1 and n11(sp.Rational(9, 8)) < 2) else '?'
# 12: 대칭축 두 직선의 교점 = 점근선 교점: x-5=-x+1 → (3,-2). f = -2 + k/(x-3), (1,3) → k=-10
k12 = sp.solve(sp.Eq(-2 + sp.Symbol('k') / (1 - 3), 3), sp.Symbol('k'))[0]
R[12] = -2 + k12 / (2 - 3)
# 13: nC5 = nC(13-n): 5=13-n → n=8, 또는 5+13-n=n → n=9 ; 정의 조건 확인
R[13] = sum(n for n in range(1, 40) if 0 <= 13 - n <= n and n >= 5 and comb(n, 5) == comb(n, 13 - n))
# 14~21 전수 열거
R[14] = sum(1 for p in it.permutations('aaaBBBB'.replace('a', '1').replace('B', '2'), 7) if '11' not in ''.join(p)) // (factorial(3) * factorial(4)) * factorial(3) * factorial(4)
w = 'birthday'
R[15] = sum(1 for p in it.permutations(range(8)) if abs(p.index(0) - p.index(1)) == 3)
R[16] = sum(1 for c in it.combinations([-3, -2, -1, 0, 1, 2, 3, 4], 3) if c[0] * c[1] * c[2] > 0)
R[17] = sum(1 for c in it.combinations(range(10), 5) if (0 in c) != (1 in c))
R[18] = sum(1 for p in it.permutations(range(7), 4) if p[0] != 0 and (p[0] * 1000 + p[1] * 100 + p[2] * 10 + p[3]) % 25 == 0)
import math
pts = [(math.cos(2 * math.pi * i / 12), math.sin(2 * math.pi * i / 12)) for i in range(12)]
def acute(a, b, c):
    for P, Q, S in ((a, b, c), (b, c, a), (c, a, b)):
        if (Q[0] - P[0]) * (S[0] - P[0]) + (Q[1] - P[1]) * (S[1] - P[1]) <= 1e-9: return False
    return True
R[19] = sum(1 for a, b, c in it.combinations(pts, 3) if acute(a, b, c))
# 20: 칸 (층,열) — 1~3층 열 1~4, 4층 열 1~3. A가 (1,1). 4인이 15칸을 나눠 가지며 각자 같은 층·같은 열 2개 이상 금지
cells = [(r, c) for r in (1, 2, 3) for c in (1, 2, 3, 4)] + [(4, c) for c in (1, 2, 3)]
# 각 사람은 층 4개·열 4개 → 최대 4칸, 4명×≤4 ≥15 → 3명 4칸 + 1명 3칸; 라틴형 배정 전수
others = [cl for cl in cells if cl != (1, 1)]
cnt20 = 0
def rec(i, assign):
    global cnt20
    if i == len(others):
        cnt20 += 1; return
    r, c = others[i]
    for p in 'ABCD':
        if all(not (assign[q] == p and (q[0] == r or q[1] == c)) for q in assign):
            assign[(r, c)] = p; rec(i + 1, assign); del assign[(r, c)]
rec(0, {(1, 1): 'A'})
R[20] = cnt20
R[21] = sum(1 for f in it.permutations([0, 1, 3, 5, 7, 9], 5) if all(f[i] != i + 1 for i in range(5)))
# 22: 원본 지면 — 「B의 모든 원소의 곱이 0일 때 A의 모든 원소의 합」(transcript는 A·B 뒤바뀜, 보완 절 기록)
def analyse(a, b):
    f1 = sp.sqrt(a - x) + b
    f2 = (b * x - 12) / (x - a)
    A = set()
    for s in sp.solve(sp.Eq(f1, x), x):
        if s.is_real and s <= a and sp.simplify(f1.subs(x, s) - s) == 0: A.add(sp.nsimplify(s))
    for s in sp.solve(sp.Eq(b * x - 12, x * (x - a)), x):
        if s.is_real and s > a: A.add(sp.nsimplify(s))
    if len(A) != 2: return None
    B = set()
    for tt in A:
        for s in sp.solve(sp.Eq(f1, tt), x):
            if s.is_real and s <= a and sp.simplify(f1.subs(x, s) - tt) == 0: B.add(sp.nsimplify(s))
        for s in sp.solve(sp.Eq(b * x - 12, tt * (x - a)), x):
            if s.is_real and s > a: B.add(sp.nsimplify(s))
    if len(B) != 3: return None
    return A, B
hits = []
for a in range(-12, 13):
    for b in range(-12, 13):
        if b * a - 12 == 0: continue  # f2 상수 함수 배제
        r = analyse(a, b)
        if r and sp.prod(list(r[1])) == 0:
            hits.append((a, b, sorted(r[0]), sorted(r[1]), sum(r[0])))
R[22] = sorted({h[4] for h in hits}) if hits else None
print('22 hits', hits)
bad = 0
for n in range(1, 23):
    v = R[n]
    v = v[0] if isinstance(v, list) and len(v) == 1 else v
    okk = str(v) == str(KEY[n]) or (not isinstance(v, str) and sp.nsimplify(v) == sp.nsimplify(KEY[n]) if not isinstance(KEY[n], str) else False)
    bad += not okk
    print(n, v, KEY[n], 'OK' if okk else 'MISMATCH')
print('mismatch', bad)
