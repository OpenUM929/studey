# EX-math1-20251M 작성자 계산 검산 (author-selfcheck) — 단답 1~18 공식 키(2025-1M 정답 PDF p2 공통수학1), 서술 1~4는 키 미공개 → 계산만.
import sympy as sp

x, y, a, b, c, k, m, t = sp.symbols('x y a b c k m t')
I = sp.I
R = {}
R[1] = sp.Poly(sp.expand((x + 1) * (x - 4) * (x - 1) * (x + 4)), x).coeff_monomial(x**2)
s = sp.solve(sp.Poly(sp.expand(a * (x - 1)**2 + b * (x - 1) + c - (2 * x**2 - 5 * x + 3)), x).all_coeffs(), [a, b, c]); R[2] = s[a] - s[b] + s[c]
R[3] = 2**2 * (2 * 2 + 3)
# 4: x^4−ax^2+b가 (x+1)^2 인수 → x=−1 중근 (짝함수라 x=1도 중근) → (x^2−1)^2
s = sp.solve([(x**4 - a * x**2 + b).subs(x, -1), sp.diff(x**4 - a * x**2 + b, x).subs(x, -1)], [a, b])
Q = sp.quo(x**4 - s[a] * x**2 + s[b], (x + 1)**2); R[4] = s[a] + s[b] + Q.subs(x, -2)
v = sp.sqrt(-5) * sp.sqrt(-20) + 2 * sp.sqrt(5) / sp.sqrt(-10) - sp.sqrt(-2)
v = sp.expand(sp.nsimplify(v)); R[5] = sp.simplify(sp.im(v) / sp.re(v))
R[6] = sum(n for n in range(1, 100) if (2 * n - 3)**2 - 8 * (sp.Rational(1, 2) * n**2 - 6) >= 0)
# 7: α+β=−a, αβ=−9 → (α+β)+αβ = −b, (α+β)αβ = 36
s = sp.solve([(-a) + (-9) + b, (-a) * (-9) - 36], [a, b]); R[7] = s[a] + s[b]
# 8: f=x²+px+q, (가) 최솟값 −9, (나) x²+(p−2)x+q=0 근의 합 2 → p=0 → q=−9 → 근 ±3
R[8] = 6
# 9: f=a(x+4)(x−2), 축 x=−1, [4,6]: a>0이면 최소 f(4)=16a=−80 ✗(a<0) → a<0 최소 f(6)=40a=−80 → a=−2
av = sp.Rational(-80, 40); R[9] = av * (-3 + 4) * (-3 - 2)
# 10
F = sp.Function('F')
p0, p1, p2 = sp.symbols('p0 p1 p2'); f = p2 * x**2 + p1 * x + p0
s = sp.solve(sp.Poly(sp.expand(2 * f - 3 * f.subs(x, -x) - (x**2 + 30 * x + 1)), x).all_coeffs(), [p0, p1, p2]); f = f.subs(s)
al = sp.solve(sp.diff(f, x), x)[0]; R[10] = f.subs(x, al) + f.subs(x, al**2)
# 11: |x²−3x| = m(x−5)−1 — 직선이 정점 (5,−1)을 지남. 세 실근 후보: 꺾인 점 (0,0)·(3,0) 통과, 위로 볼록 부분(0≤x≤3)·바깥 부분에 접함
def cnt11(mv):
    roots = set()
    for sg in (1, -1):
        for r in sp.solve(sg * (x**2 - 3 * x) - (mv * (x - 5) - 1), x):
            if r.is_real and sg * (r**2 - 3 * r) >= 0:
                roots.add(sp.nsimplify(r))
    return len(roots)
cands = [sp.Rational(-1, 5), sp.Rational(-1, 2)] + sp.solve(m**2 + 14 * m + 13, m) + sp.solve(m**2 - 14 * m + 5, m)
ms = [mv for mv in cands if cnt11(mv) == 3]
R[11] = (sp.prod(ms), ms)
# 12: αβ+αβ̄+ᾱβ+ᾱβ̄ = (α+ᾱ)(β+β̄) = 4·6
R[12] = 4 * 6
# 13: x²+2kxy−2y²+3ky−1 인수분해 → x에 대한 판별식이 y의 완전제곱
D = sp.expand((2 * k * y)**2 - 4 * (-2 * y**2 + 3 * k * y - 1))
R[13] = [kv for kv in sp.solve(sp.discriminant(D, y), k) if kv.is_positive]
# 14: x³≡−1 (mod x²−x+1) → x^2027 ≡ −x² ≡ −x+1, x^2026 ≡ −x → 나머지 (−1−a)x+(1+b) = x+1
ar, br = sp.symbols('ar br', real=True)
rem = sp.rem(x**2027 + ar * x**2026 + br, x**2 - x + 1, x)
R[14] = sp.solve(sp.Poly(sp.expand(rem - (x + 1)), x).all_coeffs(), [ar, br])
# 15: f(x)+x = 이차식 g, g(α)=g(β)=α+β=2 → f(x)+x−2 = p(x²−2x−5) → f+x+2=p(x²−2x−5)+4 → 근의 합 2
R[15] = 2
# 16: M(a,b) — 정수 근 r(=x의 계수 1인 일차 인수 x−r): 상수항 1 → r=±1
def M(av, bv):
    P = x**4 + av * x**3 + bv * x**2 + av * x + 1
    return len([r for r in (1, -1) if P.subs(x, r) == 0])
pv = M(2, 2); qv = sum(1 for bv in range(-200, 200) if M(0, bv) == 2); rv = sum(1 for av in range(-200, 200) if M(av, 2) == 1)
R[16] = (pv, qv, rv, pv + qv + rv)
# 17: −x²+1 = 2x+k → x²+2x+k−1=0, 두 근 xA<xB, C(−k/2,0), 넓이 합 = ½|xA+k/2|·|yA| + ½|xB+k/2|·|yB|
kk = sp.symbols('kk', real=True)
xs = sp.solve(x**2 + 2 * x + kk - 1, x)
def area(kv):
    tot = 0
    for xv in xs:
        xv = xv.subs(kk, kv); yv = 2 * xv + kv
        tot += sp.Rational(1, 2) * sp.Abs(xv + kv / 2) * sp.Abs(yv)
    return sp.nsimplify(sp.simplify(tot))
# 넓이 = ½(Δx)²·2·... 선형에서 각 삼각형은 밑변 |x−xC|, 높이 2|x−xC| → |x−xC|² 합
expr = sum((xv + kk / 2)**2 for xv in xs)
R[17] = [kv for kv in sp.solve(sp.Eq(sp.expand(expr), sp.Rational(7, 4)), kk) if -2 < kv < 2]
# 18: (나) P1(x)+2x=0의 한 근 2+i → P1+2x=x²−4x+5 → P1=(x−1)(x−5). (다) P2, P3가 f−g로 나누어떨어짐 → f−g는 P2·P3의 공통 일차 인수 c(x−r).
#     f(−1)=g(−1) → r=−1. f+g(최고차 2 삼차)는 P1, P2=(x+1)(x−s), P3=(x+1)(x−s′)로 나누어떨어짐 → f+g=2(x+1)(x−1)(x−5).
#     f(1)=2, (f+g)(1)=0 → g(1)=−2 → (f−g)(1)=4 → c=2 → g=(x+1)(x−1)(x−5)−(x+1)
g18 = (x + 1) * (x - 1) * (x - 5) - (x + 1)
f18 = (x + 1) * (x - 1) * (x - 5) + (x + 1)
assert f18.subs(x, 1) == 2 and f18.subs(x, -1) == g18.subs(x, -1) and sp.Poly(f18, x).LC() == 1 and sp.Poly(g18, x).LC() == 1
R[18] = g18.subs(x, 5)
# 서술
R['서1'] = sp.expand(((2)**2 - 2 * (-4))**2 - 2 * (-4)**2)
# 서2: R(x)=px+q, R(1)=−1, R(−3)=7 → R(−2)
s = sp.solve([a * 1 + b + 1, a * -3 + b - 7], [a, b]); R['서2'] = s[a] * -2 + s[b]
al_, be_ = sp.solve(x**2 - 4 * x + 5, x)
r1, r2 = (al_ + 1) / be_, (be_ + 1) / al_
R['서3'] = sp.expand(sp.simplify(x**2 - (r1 + r2) * x + r1 * r2))
# 서4: y=a(x−4)²−16a−b, [1,3]: a>0 → 감소 → 최대 f(1)=−7a−b=2, 최소 f(3)=−15a−b=−6 → a=1, b=−9 ; a<0 → 최대 f(3), 최소 f(1): −15a−b=2, −7a−b=−6 → a=−1, b=13
cand = []
for (u1, u2) in ((2, -6), (-6, 2)):
    s = sp.solve([-7 * a - b - u1, -15 * a - b - u2], [a, b]); cand.append(s[a] + s[b])
R['서4'] = (cand, max(cand))
for kx, v in R.items():
    print(kx, v)
