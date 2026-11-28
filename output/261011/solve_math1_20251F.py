# EX-math1-20251F 작성자 계산 검산 (author-selfcheck) — 공식 키(2025-1F 정답 PDF p2 공통수학1 1~23)와 대조.
import itertools as it
from math import comb, perm, factorial
import sympy as sp

x, y, a, b, c, k = sp.symbols('x y a b c k', real=True)
I = sp.I
R = {}
R[1] = sp.solve_univariate_inequality(k**2 - 8 * k < 0, k)
# 2: x > 1−a/2, x < (1−2a)/6 → 해 없음: (1−2a)/6 ≤ 1−a/2 ⇔ a ≤ 5 → 자연수 1~5 합 15
R[2] = sum(av for av in range(1, 100) if sp.Rational(1 - 2 * av, 6) <= 1 - sp.Rational(av, 2))
R[3] = sum(i - j + 1 for i in (1, 2) for j in (1, 2, 3))
s4 = sp.solve_univariate_inequality(sp.Abs(x - 1) <= 3, x) & sp.solve_univariate_inequality(x**2 - 8 * x + 15 > 0, x)
R[4] = (s4, 3 - (-2))  # −2≤x<3
A5 = sp.Matrix([[1, 2], [4, -1]]); B5 = sp.Matrix([[-3, 1], [1, 2]])
s = sp.solve(list(k * A5 + c * B5 - sp.Matrix([[5, 3], [7, -4]])), [k, c]); R[5] = s[k] * s[c]
R[6] = factorial(4) * perm(5, 3)
R[7] = max(3 * d[x] + d[y] for d in sp.solve([x**2 - y**2, x**2 - x * y + y**2 - 9], [x, y], dict=True))
R[8] = factorial(3) * 2 - 2 * 2
sol = sp.solve([sp.re(sp.expand((1 + 2 * I)**3 + a * (1 + 2 * I)**2 + (1 + 2 * I) + b)), sp.im(sp.expand((1 + 2 * I)**3 + a * (1 + 2 * I)**2 + (1 + 2 * I) + b))], [a, b])
R[9] = sol[a] + sol[b]
R[10] = comb(7, 3) - comb(4, 3) - comb(3, 3)
w = (1 + sp.sqrt(3) * I) / 2
R[11] = sp.nsimplify(sp.expand((w**5 - w**4 - 2 * w**3)**2))
A = sp.Matrix([[a, -1], [0, 2]]); B = sp.Matrix([[3, -2], [b, 1]]); C = sp.Matrix([[c, 2], [1, 2]])
s = sp.solve(list(A * B - C), [a, b, c]); R[12] = s[a] + s[b] + s[c]
# 13: a<0, b=−a, c=−6a → cx²+bx+a<0 ⇔ −6ax²−ax+a<0 ⇔ 6x²+x−1<0 (−a>0으로 나눔)
R[13] = sp.solve_univariate_inequality(6 * x**2 + x - 1 < 0, x)
# 14: 5자리 일렬, 남 A,M1,M2 / 여 B,F1
people = ['A', 'M1', 'M2', 'B', 'F1']; male = {'A', 'M1', 'M2'}
def ok14(p):
    i, j = p.index('A'), p.index('B')
    c1 = 0 < i < 4 and p[i - 1] not in male and p[i + 1] not in male
    c2 = 0 < j < 4 and p[j - 1] in male and p[j + 1] in male
    return c1 or c2
R[14] = sum(1 for p in it.permutations(people) if ok14(p))
# 15: n=2t+1, 이긴 t명 + 1명 → (t+1)C2 = 231 → t+1=22 → n=43
R[15] = [2 * t + 1 for t in range(1, 100) if comb(t + 1, 2) == 231]
A16 = sp.Matrix([[0, 1], [-1, 1]])
per = next(p for p in range(1, 20) if A16**p == sp.eye(2))
pairs = [abs(mm - nn) for mm in range(1, 101) for nn in range(1, 101) if mm != nn and (mm - nn) % per == 0]
R[16] = (per, max(pairs) + min(pairs))
t = sp.symbols('t')
ts = sp.solve(t**2 - t - 20, t)  # t=x²−3x: 5, −4
real_prod = None; im_sum = 0
for tv in ts:
    rs = sp.solve(x**2 - 3 * x - tv, x) if False else sp.solve(sp.Symbol('z')**2 - 3 * sp.Symbol('z') - tv, sp.Symbol('z'))
    if all(r.is_real for r in rs): real_prod = sp.prod(rs)
    else: im_sum = sum(rs)
R[17] = im_sum - real_prod
# 18: 3×3 격자(변 공유만 이웃), R,O,Y를 서로 이웃하지 않는 세 칸에 → 나머지 6색 6!
cells = [(r, cc) for r in range(3) for cc in range(3)]
adj = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) == 1
ind = sum(1 for tri in it.combinations(cells, 3) if not any(adj(p, q) for p, q in it.combinations(tri, 2)))
R[18] = ind * factorial(3)  # k (전체 = k·6!)
# 19: 공통근 하나: 두 식 빼면 (1−k)x² + (9k−9) = 0 → k≠1이면 x²=9 → x=±3
ks = set()
for xv in (3, -3):
    for kv in sp.solve(xv**2 - 10 * xv + 9 * k, k):
        cm = set(sp.solve(x**2 - 10 * x + 9 * kv, x)) & set(sp.solve(kv * x**2 - 10 * x + 9, x))
        if len(cm) == 1: ks.add(kv)
R[19] = (sum(ks), ks)
# 20: 1≤각≤7, b≤3, a−3<b−1<c<d<e−1
R[20] = sum(1 for av, bv, cv, dv, ev in it.product(range(1, 8), repeat=5)
            if bv <= 3 and av - 3 < bv - 1 < cv < dv < ev - 1)
R[21] = (3, 30, 30 - 3)  # (가)=3(회장 선택 3C1), (나)=30
# 22: 인수 (x−1)? → a·1+b+5a−b−6a=0 → 항상 근 1 → a x²+(a+b)x+6a … 정수 세 근
cnt = 0
for av in range(-100, 101):
    if av == 0: continue
    for bv in range(-100, 101):
        q = sp.Poly(sp.expand(sp.quo(av * x**3 + bv * x**2 + (5 * av - bv) * x - 6 * av, x - 1)), x)
        rts = sp.roots(q, x)
        if sum(rts.values()) == 2 and all(r.is_integer for r in rts) and len(rts) == 2 and 1 not in rts:
            cnt += 1
R[22] = cnt
seats = [11, 12, 13, 14, 15, 16, 17, 23, 24, 25]
cnt = 0
for p in it.permutations(seats, 4):  # A, B, 나머지 2명(구별)
    if p[0] // 10 == p[1] // 10: continue
    if any(abs(u - v) in (1, 10) for u, v in it.combinations(p, 2)): continue
    cnt += 1
R[23] = cnt
for kx, v in R.items():
    print(kx, v)
