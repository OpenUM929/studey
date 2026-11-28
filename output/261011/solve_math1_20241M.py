# EX-math1-20241M 작성자 계산 검산 (author-selfcheck, 원칙 9). 공식 키 없음(2024-1M 서답형 정답 PDF는 영어만) → 계산값이 유일 근거.
# 문항 식은 HWP EQEDIT 추출(output/261011/eq_math1_20241M.json)과 페이지 이미지 대조로 복원.
import itertools as it
import sympy as sp

x, y, k, a, b, c, p, m, t = sp.symbols('x y k a b c p m t')
R = {}
# 1
A, B = sp.symbols('A B')
s = sp.solve([2 * A + B - (5 * x**3 - 3 * x**2 + 6 * x + 6), A - B - (x**3 - 3 * x**2 + 3 * x + 3)], [A, B])
R[1] = (sp.expand(s[A]), sp.expand(s[B]))
# 2 판별식 D/4 >= 0
R[2] = sp.solve_univariate_inequality(4 - (5 - a) >= 0, a, relational=True)
# 3
e = sp.Poly(sp.expand(6 * x**2 - 11 * x + 4 - (a * x * (x - 1) + b * (x - 1) * (x - 2) + c * x * (x - 2))), x).all_coeffs()
s = sp.solve(e, [a, b, c]); R[3] = s[a] + s[b] + s[c]
# 4
P, Q = sp.symbols('P Q')
s = sp.solve([-3 * P + Q + 1, P / 3 + Q - 9], [P, Q]); R[4] = s[P] * x + s[Q]
# 5 t=x^2+9x → t(t+18)+k 완전제곱
R[5] = sp.solve(sp.discriminant(t * (t + 18) + k, t), k)[0]
# 6
u, v = sp.symbols('u v', real=True)
z = u + sp.I * v
s = sp.solve([sp.re(sp.expand(3 * z - 2 * sp.conjugate(z) - 5 - 15 * sp.I)), sp.im(sp.expand(3 * z - 2 * sp.conjugate(z) - 5 - 15 * sp.I))], [u, v])
R[6] = s[u]**2 + s[v]**2
# 7
aa, bb = 2 + sp.sqrt(3), 2 - sp.sqrt(3)
R[7] = sp.simplify(aa**2 + aa**3 + aa**4 + bb**2 + bb**3 + bb**4)
# 8 k 무관 중근: D/4 = 0 항등
D = sp.expand((k + a)**2 - (k**2 + k * (b - 3) + (a - 3)**2))
s = sp.solve(sp.Poly(D, k).all_coeffs(), [a, b]); R[8] = s[a] + s[b]
# 9 √(a−8)√(10−2a) = −√((a−8)(10−2a)) ⇔ a−8≤0, 10−2a≤0 (음수·음수 또는 0)
R[9] = sum(n for n in range(-50, 50) if n - 8 <= 0 and 10 - 2 * n <= 0)
# 10 a를 잘못: b/c 비 = 근의 합/곱 비 → b:c = −(3/2):(1/2); c를 잘못: −b/a = 3
#   → b=−3a, c=a·(1/2)/(3/2)·... : c/b = (1/2)/(−3/2) → c = a
R[10] = sp.solve(x**2 - 3 * x + 1, x)
# 11 x^2−(2a+2)x+a^2−4a+k−2=0, D/4>0 → k<6a+3 → f(a)=6a+2
def f11(av):
    return sum(1 for kv in range(1, 200) if (av + 1)**2 - (av**2 - 4 * av + kv - 2) > 0)
R[11] = sum(f11(i) for i in range(1, 5))
# 12 D/4 = ab−2a−4b−7 = 0 정수해 중 ab 최대
best = None
for av in range(-200, 200):
    for bv in range(-200, 200):
        if (av + bv)**2 - (av + 1)**2 - (bv + 2)**2 - av * bv - 2 == 0:
            best = av * bv if best is None else max(best, av * bv)
R[12] = best
# 13 f=−(x−a/2)^2+b. ㄱ: −x^2−a^2/4=0 → a≠0이면 교점 0 (a=0일 때만 1점) → 거짓. ㄴ 참. ㄷ [0,a] 최솟값 = f(0) = b−a^2/4 ≠ b → 거짓
f13 = -x**2 + a * x + b - a**2 / 4
gx_ = [len([r for r in sp.solve(sp.Eq(f13.subs({a: av, b: 1}), av * x + 1), x) if r.is_real]) for av in (1, 2, -3)]
x_cut = [len([r for r in sp.solve(f13.subs({a: av, b: 1}), x) if r.is_real]) for av in (1, 2, -3)]
d_min = [min(f13.subs({a: av, b: 1, x: 0}), f13.subs({a: av, b: 1, x: av})) for av in (1, 2)]
R[13] = ('ㄱ' if all(n == 1 for n in gx_) else '') + ('ㄴ' if all(n == 2 for n in x_cut) else '') + ('ㄷ' if all(v == 1 for v in d_min) else '')
# 14 f'(±1)=0 → f = p x^3 − 3p x + q
f14 = p * x**3 - 3 * p * x + c
s = sp.solve([f14.subs(x, 1) - 1, f14.subs(x, -1) + 1], [p, c])
f14 = f14.subs(s)
assert sp.rem(f14 - 1, (x - 1)**2) == 0 and sp.rem(f14 + 1, (x + 1)**2) == 0
R[14] = f14.subs(x, 2)
# 15
def nreal(av):
    return len(set(r for r in sp.solve(x**3 - 7 * x**2 + (av + 6) * x - av, x) if r.is_real))
cands = set(sp.solve(sp.discriminant(x**2 - 6 * x + a, x), a)) | set(sp.solve((x**2 - 6 * x + a).subs(x, 1), a))
R[15] = sum(av for av in cands if nreal(av) == 2)
# 16 g(m): m<0 → f(0), 0≤m≤2 → 2m+4, m>2 → f(2)
def gm(mv):
    xs = [0, 2] + ([mv] if 0 <= mv <= 2 else [])
    return min((xx**2 - 2 * mv * xx + mv**2 + 2 * mv + 4) for xx in xs)
grid = [sp.Rational(i, 100) for i in range(-500, 500)]
mn = min(grid, key=gm)
R[16] = mn + gm(gm(mn)) if False else mn + gm(gm(mn))  # α + g(p), p = g(α)
# 17 z̄=−z → z=vi(v 실수, 0 포함). 대입 후 실·허부
vv = sp.symbols('vv', real=True)
ks = set()
for kv in sp.solve((k**2 + k - 6) * (k**2 - 3 * k - 4), k):
    expr = sp.expand((vv * sp.I)**2 + (kv**2 - 3 * kv - 4) * vv * sp.I + (kv**2 + kv - 6))
    sols = sp.solve([sp.re(expr), sp.im(expr)], vv, dict=True)
    if any(sv[vv].is_real for sv in sols):
        ks.add(kv)
R[17] = (sp.prod(ks), sorted(ks))
# 18 deg g = 2: g=x^2+2x+c (x^3 계수 소거) → f(−1)=4, f(0)≠0
cc = sp.symbols('cc')
gx = x**2 + 2 * x + cc
fx = sp.expand(x * gx * (x + 1) + gx**2 - x**4 - 4 * x**3)
assert sp.degree(sp.expand(gx**2 - x**4 - 4 * x**3), x) < 3
sol = [cv for cv in sp.solve(fx.subs(x, -1) - 4, cc) if fx.subs({x: 0, cc: cv}) != 0]
R[18] = [fx.subs({x: 2, cc: cv}) for cv in sol]
# 서술1~4
R['서1'] = sp.div(x**3 + x**2 + 10 - 6, x + 2)
R['서2'] = sp.factor(2 * x**2 - 5 * x * y - 3 * y**2 + x + 4 * y - 1)
fp = sp.expand((x - p)**2 + 2 * (x - p) + 5 - p)
R['서3'] = [pv for pv in sp.solve(fp.subs(x, 0) - 9, p) if sp.discriminant(fp.subs(p, pv), x) < 0]
# 서4: s=ᾱ+β=−3i, (ᾱ)^2+β^2=−5+4i → ᾱβ=(s^2−(−5+4i))/2 ; 곱 = |ᾱβ|^2
w = sp.expand(((-3 * sp.I)**2 - (-5 + 4 * sp.I)) / 2)
R['서4'] = sp.expand(w * sp.conjugate(w))
for kk, vv_ in R.items():
    print(kk, vv_)
