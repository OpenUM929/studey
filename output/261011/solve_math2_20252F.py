# EX-math2-20252F 23문항 작성자 계산 검산 (261011, Opus author-selfcheck). 정답지 대조 전에 실행.
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp
x, y, a, b, c, k, m = sp.symbols('x y a b c k m', real=True)
ans = {}
# 1
s = set()
for A in [i/2 for i in range(-40, 41)]:
    if A == 2: continue
    X = {p+q for p in (2, A) for q in (2, 3, 4, 5)}
    if len(X) == 7: s.add(A)
ans[1] = (sorted(s), sum(s))
# 2
U = set(range(1, 21)); A = {i for i in U if i % 6 == 0}; B = {i for i in U if 18 % i == 0}
ans[2] = len(U - A - B)
# 3
A = {2, 6}; B = {2, 4, 6, 8, 10, 12}; rest = sorted(B - A)
ans[3] = sum(1 for r in range(len(rest)+1) for S in combinations(rest, r) if len(S)+2 >= 4)
# 4 (A△B)△B = A
ans[4] = 7
# 5: P⊂Q, ~r ⊂ ~q ... (나) ~q는 ~r의 필요조건: ~r ⇒ ~q, i.e. Q ⊂ R. So P⊂Q⊂R
#   ㄱ Q−P=∅ ⇔ Q⊂P (not necessarily) ; ㄴ P⊂R true ; ㄷ R^C ⊂ (Q∪R)^C = Q^C∩R^C = R^C (since Q⊂R) true
ans[5] = 'ㄴ,ㄷ'
# 6 p: -2a<=x<=2a, q: -1<=x<=7, need Q⊂P: 2a>=7 and -2a<=-1 → a>=3.5 → 4
ans[6] = min(n for n in range(1, 20) if 2*n >= 7 and -2*n <= -1)
# 7 (4x+1/y)(1/x+9y)=4+36xy+1/(xy)+9 ≥ 13+2*6=25
t = sp.symbols('t', positive=True); ans[7] = sp.minimum(13+36*t+1/t, t, sp.Interval.open(0, sp.oo))
# 8 f(x)=(x-2)^2 on x>=k, onto x>=k, k>=2, f(k)=k → (k-2)^2=k → k=1 or 4 → k=4
ans[8] = [r for r in sp.solve((k-2)**2-k, k) if r >= 2]
# 9 brute force bijections
from itertools import permutations
sol = []
for p in permutations(range(1, 6)):
    f = dict(zip(range(1, 6), p)); inv = {v: u for u, v in f.items()}
    if f[2] == 4 and inv[3] == 1 and f[5] == 1 and f[f[1]] == 2:
        sol.append(f[4] + inv[inv[2]])
ans[9] = sol
# 10 f(x)=3x+|x-4|: x<4: 2x+4 (range 4..12), x>=4: 4x-4 (>=12). inverse: (x-4)/2 for 4<=x<12 → a=-2, b=12; (x+4)/4 → c=1/4
ans[10] = F(-2)*12*F(1, 4)
# 11
aa = sp.symbols('aa'); expr = 1/(x*(x+1))+2/((x+1)*(x+3))+3/((x+3)*(x+6))
ans[11] = sp.simplify(expr*x*(x+6))
# 12 asymptotes x=-2 → c=2, y=-3 → a=-3, passes (1,-2): (-3+b)/3=-2 → b=-3
ans[12] = -3 + (-3) + 2
# 13 y=(-x+1)/(x+3) = -1 + 4/(x+3); shift a, -2: -3 + 4/(x-a+3); equal (bx+c)/(x+2) → -a+3=2 → a=1; -3+4/(x+2)=(-3x-2)/(x+2) → b=-3,c=-2
ans[13] = 1*(-3)*(-2)
# 14 f(x)=a√(9-bx)+c, endpoint (3,1): 9-3b=0 → b=3, c=1; f(0)=7: 3a+1=7 → a=2; f(-9)=2√36+1=13
ans[14] = 2*6+1
# 15 n<100: not(5|n) or n%4!=3 = total - (5|n and n%4==3)
ans[15] = sum(1 for n in range(1, 100) if n % 5 != 0 or n % 4 != 3)
# 16
def G(t, A): return t**2 if t >= A else 2*t-6
sols = []
for A in sp.solve(sp.Symbol('z'), sp.Symbol('z')): pass
z = sp.symbols('z', real=True)
# g(f(1)) = g(1+a): 1+a>=a always → (1+a)^2 ; f(g(4)) = g(4)+a : 4>=a → 16+a ; else 2+a
cands = [r for r in sp.solve((1+z)**2 + 16 + z - 57, z) if r <= 4] + [r for r in sp.solve((1+z)**2 + 2 + z - 57, z) if r > 4]
ans[16] = (cands, sp.prod(cands))
# 17 √(x-3) and y=mx+1 two points: tangent: m>0, line through (3,0)? m=-1/3 passes (3,0) negative. Two intersections: 0<=? compute
# substitute: x-3=(mx+1)^2, mx+1>=0, x>=3
ms = sp.symbols('ms')
tang = sp.solve(sp.discriminant(sp.expand((ms*x+1)**2-(x-3)), x), ms)
ans[17] = ('tangent m', tang, 'line through (3,0): m=', F(-1, 3))
# 18 sum of minima over nonempty subsets of {1..6}: element i is min of 2^(6-i) subsets
ans[18] = sum(i*2**(6-i) for i in range(1, 7))
# 19 statement false ⇔ exists x with p and q: (k-1,k+1) ∩ (k/2-4, k/2+4) nonempty
ans[19] = sum(1 for K in range(1, 200) if max(K-1, K/2-4) < min(K+1, K/2+4))
# 20
cnt = 0
for r in range(1, 11):
    for S in combinations(range(1, 11), r):
        S = set(S)
        if not (S & {1, 2, 3, 4, 5}) <= {1, 3, 5}: continue
        prod = 1
        for e in S: prod *= e
        if prod % 15 == 0: cnt += 1
ans[20] = cnt
# 21
A_ = sp.symbols('A_', positive=True)
slope = (1/A_ + 1)/(A_ + 1)  # = 1/A_
line = lambda X: slope*(X+1) - 1
Px = sp.solve(line(x), x)[0]; Qy = line(0)
S1 = sp.simplify(sp.Rational(1, 2)*sp.Abs(Px)*sp.Abs(Qy).subs({}))
S1 = sp.simplify(sp.Rational(1, 2)*Px*(-Qy))
S2 = sp.simplify(sp.Rational(1, 2)*(A_-Px)*(1/A_))
tot = sp.simplify(S1+S2); crit = [r for r in sp.solve(sp.diff(tot, A_), A_) if r.is_real and r > 1]
ans[21] = ('S1+S2', tot, crit, [sp.nsimplify(sp.simplify(r*tot.subs(A_, r))) for r in crit])
# 22 path A(0)->B(2)->C(4)->D(6)->E(8). Coordinates: E(0,0) A(2,0) B(2,2) D(0,2) C(1,2+√3)
s3 = sp.sqrt(3)
def area(X):
    X = sp.nsimplify(X)
    if X <= 2: P = (2, X)
    elif X <= 4: t_ = X-2; P = (2 - t_/2, 2 + s3*t_/2)
    elif X <= 6: t_ = X-4; P = (1 - t_/2, 2 + s3 - s3*t_/2)
    else: t_ = X-6; P = (0, 2 - t_)
    return sp.Rational(1, 2)*2*P[1]
# f(x) piecewise height: 0<x<=2: x; 2..4: 2+√3/2 (x-2); 4..6: 2+√3-√3/2(x-4); 6..8: 8-x
X = sp.symbols('X', real=True)
pieces = [(X, (0, 2)), (2+s3/2*(X-2), (2, 4)), (2+s3-s3/2*(X-4), (4, 6)), (8-X, (6, 8))]
def solve_f(val):
    out = []
    for e, (lo, hi) in pieces:
        for r in sp.solve(sp.Eq(e, val), X):
            if (lo < r <= hi) if lo == 0 else (lo < r <= hi) or (lo == 6 and lo <= r < hi):
                out.append(sp.nsimplify(r))
    return sorted(set(out), key=lambda v: float(v))
inner = solve_f(sp.Rational(5, 2))
outs = []
for v in inner:
    if 0 < v < 8: outs += solve_f(v)
outs = sorted(set(outs), key=float)
ans[22] = (inner, outs, sp.nsimplify(sp.simplify(sp.prod(outs))))
# 23
cnt = []
for A1 in range(1, 60):
    for B1 in range(1, 60):
        if A1 in (1, 2) or B1 == 2 or A1*B1 >= 18: continue
        AA = {1, 2, A1}; BB = {2, B1}
        Xs = {p+q for p in AA for q in BB}; Ys = {p*q for p in AA for q in BB}
        if len(Xs | Ys) + len(Xs & Ys) == 10: cnt.append((A1, B1))
ans[23] = (len(cnt), cnt)
for i in sorted(ans): print(i, ans[i])
