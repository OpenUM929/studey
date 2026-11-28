# EX-math1-20241F 작성자 계산 검산 (author-selfcheck, 원칙 9) — 공식 키(2024-1F 서답형정답.pdf 수학 열)와 대조.
import itertools as it
import math
import sympy as sp

x, y, a, b, c, m, n, r, t = sp.symbols('x y a b c m n r t', real=True)
R = {}
R[1] = ((2 * 4 + 1 * -2) / 3, (2 * 8 + 1 * 2) / 3)
R[2] = (-2 - 3) - (0 - -4)
R[3] = sp.And(sp.solve_univariate_inequality(3 * x - 2 > 7, x), sp.solve_univariate_inequality(x**2 - 5 * x - 6 <= 0, x))
R[4] = sp.expand(3 * x - 1 * y - 10)  # 접선 3x−y=10
assert 3 * 3 - (-1) == 10
R[5] = sp.solve(sp.Eq((a + 2 - 8) * (-2 - 4), (4 - 8) * (a - 4)), a)  # 기울기 (8−4)/(4+2)
R[6] = len([av for av in range(-50, 50) if av - 1 > 0 and 4 * (av - 1)**2 - 3 * av * (av - 1) <= 0])  # 「이차」부등식 → a≠1 (a=1이면 3≥0으로 성립하지만 이차가 아님)
s = sp.solve([sp.Eq((2)**2 + (-1)**2, (2 - 1)**2 + (-1 - a)**2), sp.Eq(4 + 1, (2 - b)**2 + 1)], [a, b], dict=True)
R[7] = [d[a] + d[b] for d in s if d[a] > 0 and d[b] > 0]
# 8 접점현(극선): 점 (t, 2t−9)에서 (t−1)(x−1)+(2t−14)(y−5)=25 → t에 무관한 정점
eq8 = sp.expand((t - 1) * (x - 1) + (2 * t - 9 - 5) * (y - 5) - 25)
s = sp.solve(sp.Poly(eq8, t).all_coeffs(), [x, y]); R[8] = 12 * (s[x] + s[y])
# 9 평행: 1/2 = a/(−b) (≠2/−3), 수직: 1·1 + a·(−(b−3)) = 0
s = sp.solve([sp.Eq(-b, 2 * a), sp.Eq(1 - a * (b - 3), 0)], [a, b], dict=True)
R[9] = [d[a]**2 + d[b]**2 for d in s if d[a].is_integer and d[b].is_integer]
# 10 xy=−3, x+y=6 → (x−y)^2=36+12
R[10] = sp.sqrt(36 + 12)
# 11 x축 대칭: 직선1의 y→−y = 직선2 → 계수 비례(상수항 5 같음) → n=m+1, −(m−2)=n−1
s = sp.solve([n - (m + 1), -(m - 2) - (n - 1)], [m, n]); R[11] = s[m]**2 + s[n]**2
# 12 (1,5)→(−1,a): 이동 (−2, a−5) → (x+2)^2+(y−a+5)^2=21
e12 = sp.expand((x + 2)**2 + (y - a + 5)**2 - 21)
s = sp.solve([sp.Poly(e12, x, y).coeff_monomial(y) + 8], [a])
av = s[a]; e = sp.expand(e12.subs(a, av)); bv = sp.Poly(e, x, y).coeff_monomial(x); cv = sp.Poly(e, x, y).coeff_monomial(1)
R[12] = av + bv - cv
# 13 x−3<ax+b<x−2a+3b ⇒ (1−a)x 관련; 해 −2<x<6
sols = []
for av_ in [sp.Rational(k, 6) for k in range(-60, 60)]:
    if av_ == 1: continue
    # 두 부등식 (a−1)x > −3−b, (a−1)x < −2a+3b−b → a−1 부호별 해
    for bv_ in [sp.Rational(k, 6) for k in range(-120, 120)]:
        lo = (-3 - bv_) / (av_ - 1); hi = (-2 * av_ + 2 * bv_) / (av_ - 1)
        if av_ - 1 > 0 and (lo, hi) == (-2, 6) or av_ - 1 < 0 and (hi, lo) == (-2, 6):
            sols.append(av_ + bv_)
R[13] = sorted(set(sols))
# 14 기울기 −4/3과 45°: tan 공식 |(k+4/3)/(1−4k/3)|=1
ks = sp.solve(sp.Eq((t + sp.Rational(4, 3))**2, (1 - sp.Rational(4, 3) * t)**2), t)
R[14] = [sp.expand(y - (kk * x + 2)) for kk in ks]
# 15 f(n): |x−n|+|x−n²| ≤ n²−n+4, 폭 n²−n ≤ … → 정수 개수
def f15(nv):
    return sum(1 for xv in range(-5000, 5000) if abs(xv - nv) + abs(xv - nv * nv) <= nv * nv - nv + 4)
R[15] = sum(nv for nv in range(1, 40) if f15(nv) <= 47)
# 16 a<0, 근 −1, 3 → b=−2a, c=−3a → bx²−cx−a<0 ⇔ −2ax²+3ax−a<0 ⇔ 2x²−3x+1<0 (a<0으로 나눔 부호 유지 주의)
R[16] = sp.solve_univariate_inequality(sp.expand((-2 * x**2 + 3 * x - 1) * -1) < 0, x)
# 17 △PAO 최대: OA 고정, P에서 OA까지 거리 최대 = 중심 거리 + 반지름 (P가 제4사분면에 있는지 확인)
cx, cy, rr = 4, 0, 4
d0 = abs(cx - cy) / sp.sqrt(2)          # 직선 OA: y=x
area = sp.Rational(1, 2) * sp.sqrt(32) * (d0 + rr)
px, py = cx + rr / sp.sqrt(2), cy - rr / sp.sqrt(2)
assert px > 0 and py < 0
R[17] = sp.simplify(area)
# 18 B는 x축, C는 y=x 위 → A의 대칭점 A'(4,−2), A''(2,4) → 직선 A'A''과 교점
A1, A2 = sp.Point(4, -2), sp.Point(2, 4)
L = sp.Line(A1, A2)
Bp = L.intersection(sp.Line(sp.Point(0, 0), sp.Point(1, 0)))[0]
Cp = L.intersection(sp.Line(sp.Point(0, 0), sp.Point(1, 1)))[0]
R[18] = Bp.x + Cp.x
# 19 PR, QS ⟂ 방향 — 정사각형: 변 AB(P), CD(R) 평행, BC(Q), DA(S) 평행, 기울기 k로 두고 두 거리 같음
kk = sp.symbols('kk', real=True)
dPR2 = (5 * kk - 5)**2 / (kk**2 + 1)          # AB∥CD (기울기 kk, P·R 지남) 사이 거리²
dQS2 = ((-4 + 4 * kk) - (-1 - 2 * kk))**2 / (1 + kk**2)  # BC∥DA (x+kk·y=상수, Q·S 지남) 사이 거리²
sol = [sv for sv in sp.solve(sp.Eq(dPR2, dQS2), kk) if sv != 0]
R[19] = sorted(set(sp.simplify(dPR2.subs(kk, sv)) for sv in sol))  # 후보 넓이(변의 순서 조건으로 선별은 아래 주석)
# 20 닮음비 3:2 → CP:CA = 2:3, P는 직선 AC 위 두 점
A, B, C = sp.Point(-1, 2), sp.Point(2, -4), sp.Point(5, 5)
P1 = C + (A - C) * sp.Rational(2, 3); P2 = C - (A - C) * sp.Rational(2, 3)
G = (B + P1 + P2) / 3; R[20] = (G.x, G.y)
# 21 y=|x|와 원 (1,2) 반지름 r 교점 수
def f21(rv):
    pts = set()
    for sg in (1, -1):
        for s_ in sp.solve(sp.Eq((x - 1)**2 + (sg * x - 2)**2, rv**2), x):
            if s_.is_real and sg * s_ >= 0:
                pts.add((sp.nsimplify(s_), sp.nsimplify(sg * s_)))
    return len(pts)
R[21] = sum(f21(rv) for rv in [sp.sqrt(17) / 2, 3 * sp.sqrt(2) / 2, sp.sqrt(19) / 2, sp.sqrt(5)])
# 22 PQ+RS, 거리 d1²+d2²=a², 현 2√(1−d1²)+2√(1−d2²) 최대는 d1²=d2²=a²/2
d = sp.symbols('d', nonnegative=True)
expr = 2 * sp.sqrt(1 - d) + 2 * sp.sqrt(1 - (a**2 - d))
R[22] = sp.simplify(expr.subs(d, a**2 / 2))
# 23 f(m)·f(−1/m)=4, 직선 y−3=m(x−1)
def cnt(mv):
    pts = set()
    ln = lambda X: mv * (X - 1) + 3
    for (h, k_, rr2) in ((0, 0, 9), (-2, -1, 5)):
        for s_ in sp.solve(sp.Eq((x - h)**2 + (ln(x) - k_)**2, rr2), x):
            if s_.is_real:
                pts.add((sp.nsimplify(s_), sp.nsimplify(ln(s_))))
    return len(pts)
grid = [sp.Rational(k, 24) for k in range(1, 120)] + [sp.Rational(4, 3), sp.Rational(1, 2)]
ok = sorted(set(mv for mv in grid if cnt(mv) * cnt(-1 / mv) == 4))
R[23] = ok
for kx, v in R.items():
    print(kx, v)
