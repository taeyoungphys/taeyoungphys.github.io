# -*- coding: utf-8 -*-
"""대학원 QM 03편 — 본문과 풀이에 새로 넣은 계산의 검산. ħ 와 m 은 기호로 두고, 수치 계산에서는 1 로 둔다."""
import sys
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

BAD = []
I, pi = sp.I, sp.pi
hb, m, L, t, k, w = sp.symbols("hbar m L t k omega", positive=True)
x, y, z = sp.symbols("x y z", real=True)
XYZ = (x, y, z)


def ok(name, cond):
    print("  %s %s" % ("OK  " if cond else "틀림", name))
    if not cond:
        BAD.append(name)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


grad = lambda f: [sp.diff(f, q) for q in XYZ]
div = lambda v: sum(sp.diff(c, q) for c, q in zip(v, XYZ))
lap = lambda f: div(grad(f))

# ------------------------------------------------------------ 1~4절
H = sp.Matrix([[1, 2 - I], [2 + I, -1]])
Ut = (-I * H * t / hb)
ser = sum(((Ut ** n) / sp.factorial(n) for n in range(1, 9)), sp.eye(2))
low = sum(((Ut ** n) / sp.factorial(n) for n in range(1, 8)), sp.eye(2))
ok("1절 급수의 미분 dU/dt = -(i/ħ)H U (항마다 비교)", sp.simplify(sp.diff(ser, t) + I / hb * H * low) == sp.zeros(2))
E1, E2 = sp.symbols("E1 E2", real=True)
f1, f2 = sp.symbols("u1 u2", real=True)
ph = lambda E: sp.exp(-I * E * t / hb)
ps = (f1 * ph(E1) + f2 * ph(E2)) / sp.sqrt(2)
ok("4절 두 state 를 더한 |ψ|²", zero((ps * sp.conjugate(ps) - (f1**2 + f2**2) / 2 - f1 * f2 * sp.cos((E2 - E1) * t / hb)).rewrite(sp.exp)))

# ------------------------------------------------------------ 5절: finite square well (z0 = √(2mV0) a/ħ)
def levels(z0):
    ev = lambda q: q * np.sin(q) - np.sqrt(z0**2 - q**2) * np.cos(q)
    od = lambda q: q * np.cos(q) + np.sqrt(z0**2 - q**2) * np.sin(q)
    out = []
    for f, nm in ((ev, "even"), (od, "odd")):
        g = np.linspace(1e-6, z0 - 1e-9, 4001)
        for a, b in zip(g[:-1], g[1:]):
            if f(a) * f(b) < 0:
                q = brentq(f, a, b, xtol=1e-14)
                out.append((q * q / z0**2 - 1, nm))
    return sorted(out)


def shoot(z0, e, xs, X0=-4.0):
    """왼쪽 끝에서 e^{κx} 로 출발해 오른쪽으로 적분한다. e = E/V0, 길이의 단위는 a."""
    kap = z0 * np.sqrt(-e)
    rhs = lambda q, u: [u[1], z0**2 * ((-1.0 if abs(q) < 1 else 0.0) - e) * u[0]]
    us, u, a = [], [1.0, kap], X0
    for b in (-1.0, 1.0, xs[-1]):
        s = solve_ivp(rhs, (a, b), u, rtol=1e-11, atol=1e-13, dense_output=True)
        us.append((a, b, s.sol)); u, a = s.y[:, -1], b
    return np.array([next(f for lo, hi, f in us if q <= hi)(q)[0] for q in xs])


lv2, lv3 = levels(2.0), levels(3.0)
print("      z0=2:", lv2, "\n      z0=3:", lv3)
ok("5절 z0 = 3 이면 bound state 가 둘", len(lv3) == 2)
e0 = lv2[0][0]
xs = np.array([4.0])
A = [shoot(2.0, e, xs)[0] for e in (e0 - .03, e0, e0 + .03)]
print("      x=4a 에서의 u:", A)
ok("5절 eigenvalue 양쪽에서 발산 방향이 반대이고, eigenvalue 에서는 0 에 가깝다", A[0] > 1 and A[2] < -1 and abs(A[1]) < 1.01)

# ------------------------------------------------------------ 6절
x0 = sp.symbols("x0", positive=True)
u0 = sp.exp(-x**2 / (2 * x0**2)) / (pi**sp.Rational(1, 4) * sp.sqrt(x0))
u1 = sp.simplify((x * u0 - x0**2 * sp.diff(u0, x)) / (sp.sqrt(2) * x0))
ok("6절 u1 = √2 (x/x0) u0", zero(u1 - sp.sqrt(2) * x / x0 * u0))
ok("6절 <0|x|1> = x0/√2", sp.simplify(sp.integrate(u0 * x * u1, (x, -sp.oo, sp.oo)) - x0 / sp.sqrt(2)) == 0)
ok("6절 <0|p|1> = -iħ/(√2 x0) = -i√(mħω/2)", sp.simplify(sp.integrate(u0 * (-I * hb) * sp.diff(u1, x), (x, -sp.oo, sp.oo)) + I * hb / (sp.sqrt(2) * x0)) == 0)

# ------------------------------------------------------------ 8절 (u, v, V 는 임의의 실함수)
a, b, VR, VI = [sp.Function(n, real=True)(*XYZ, t) for n in ("a", "b", "VR", "VI")]
p, pc = a + I * b, a - I * b
V, Vc = VR + I * VI, VR - I * VI
dp = I * hb / (2 * m) * lap(p) - I / hb * V * p
dpc = -I * hb / (2 * m) * lap(pc) + I / hb * Vc * pc
j = [-I * hb / (2 * m) * (pc * sp.diff(p, q) - sp.diff(pc, q) * p) for q in XYZ]
rho = p * pc
ok("8절 ∂ρ/∂t + ∇·j = (2/ħ) Im V ρ", zero(pc * dp + dpc * p + div(j) - 2 / hb * VI * rho))
ok("8절 ∇·(ψ*∇ψ − (∇ψ*)ψ) = ψ*∇²ψ − (∇²ψ*)ψ", zero(div([pc * sp.diff(p, q) - sp.diff(pc, q) * p for q in XYZ]) - pc * lap(p) + lap(pc) * p))
ok("8절 손글씨 ½[ψ*(p/m)ψ + c.c.] = j", all(zero((pc * (-I * hb / m) * sp.diff(p, q) + p * (I * hb / m) * sp.diff(pc, q)) / 2 - jj) for q, jj in zip(XYZ, j)))
ok("8절 ψ*∇ψ 의 허수부 = (a∇b − b∇a)", zero(hb / m * (a * sp.diff(b, x) - b * sp.diff(a, x)) - j[0]))
A_, B_ = sp.symbols("A B")
pw, pwc = A_ * sp.exp(I * k * x) + B_ * sp.exp(-I * k * x), sp.conjugate(A_) * sp.exp(-I * k * x) + sp.conjugate(B_) * sp.exp(I * k * x)
ok("8절 Ae^{ikx}+Be^{-ikx} 의 j = (ħk/m)(|A|²−|B|²)", zero(-I * hb / (2 * m) * (pwc * sp.diff(pw, x) - sp.diff(pwc, x) * pw) - hb * k / m * (A_ * sp.conjugate(A_) - B_ * sp.conjugate(B_))))
sg, q0, al = sp.symbols("sigma q alpha", positive=True)
g = (2 * pi * sg**2)**sp.Rational(-1, 4) * sp.exp(-x**2 / (4 * sg**2) + I * q0 * x + I * al * x**2)
gc = (2 * pi * sg**2)**sp.Rational(-1, 4) * sp.exp(-x**2 / (4 * sg**2) - I * q0 * x - I * al * x**2)
jj = sp.simplify(-I * hb / (2 * m) * (gc * sp.diff(g, x) - sp.diff(gc, x) * g))
pm = sp.integrate(sp.simplify(gc * (-I * hb) * sp.diff(g, x)), (x, -sp.oo, sp.oo))
ok("8절 (2.192) Gaussian packet 에서 ∫j dx = <p>/m", sp.simplify(sp.integrate(sp.expand(jj), (x, -sp.oo, sp.oo)) - pm / m) == 0 and sp.simplify(pm - hb * q0) == 0)
# 상자 안의 예
U = lambda n: sp.sqrt(2 / L) * sp.sin(n * pi * x / L)
En = lambda n: n**2 * pi**2 * hb**2 / (2 * m * L**2)
om = (En(2) - En(1)) / hb
ok("8절 예 ω = 3π²ħ/2mL²", zero(om - 3 * pi**2 * hb / (2 * m * L**2)))
B2 = (U(1) * sp.exp(-I * En(1) * t / hb) + U(2) * sp.exp(-I * En(2) * t / hb)) / sp.sqrt(2)
B2c = (U(1) * sp.exp(I * En(1) * t / hb) + U(2) * sp.exp(I * En(2) * t / hb)) / sp.sqrt(2)
rb = (U(1)**2 + U(2)**2) / 2 + U(1) * U(2) * sp.cos(om * t)
jb = 2 * pi * hb / (m * L**2) * sp.sin(pi * x / L)**3 * sp.sin(om * t)
num = {hb: 1.1, m: 0.7, L: 1.3, t: 0.37}
c1 = sp.lambdify(x, (B2 * B2c - rb).subs(num), "numpy"); c2 = sp.lambdify(x, (-I * hb / (2 * m) * (B2c * sp.diff(B2, x) - sp.diff(B2c, x) * B2) - jb).subs(num), "numpy")
gx = np.linspace(0, 1.3, 27)
ok("8절 예 ρ 와 j = (2πħ/mL²) sin³(πx/L) sin ωt", max(abs(c1(gx))) < 1e-12 and max(abs(c2(gx))) < 1e-12)
ok("8절 예 ∂ρ/∂t + ∂j/∂x = 0", sp.simplify(sp.expand_trig(sp.diff(rb, t) + sp.diff(jb, x))) == 0)
half = sp.integrate(rb, (x, 0, L / 2))
ok("2.24 왼쪽 절반의 확률 = ½ + (4/3π) cos ωt", sp.simplify(half - sp.Rational(1, 2) - 4 / (3 * pi) * sp.cos(om * t)) == 0)
ok("2.24 그 변화율 = −j(L/2)", sp.simplify(sp.diff(half, t) + jb.subs(x, L / 2)) == 0)

# ------------------------------------------------------------ 9, 10절
R = sp.Function("R", positive=True)(*XYZ, t)                       # R = √ρ
S = sp.Function("S", real=True)(*XYZ, t)
Vr = sp.Function("V", real=True)(*XYZ)
e = sp.exp(I * S / hb)
ps, psc = R * e, R / e
gS = grad(S)
ok("9절 (2.194)", all(zero(psc * sp.diff(ps, q) - R * sp.diff(R, q) - I / hb * R**2 * sp.diff(S, q)) for q in XYZ))
ok("9절 (2.195) j = ρ∇S/m", all(zero(-I * hb / (2 * m) * (psc * sp.diff(ps, q) - sp.diff(psc, q) * ps) - R**2 * sp.diff(S, q) / m) for q in XYZ))
ok("9절 ħ²|∇ψ|² = ħ²|∇√ρ|² + ρ|∇S|²", zero(sum(hb**2 * sp.diff(ps, q) * sp.diff(psc, q) - hb**2 * sp.diff(R, q)**2 - R**2 * sp.diff(S, q)**2 for q in XYZ)))
ok("9절 ground state: <p²> = ħ²∫(√ρ')² = ħ²/2x0² (= mħω/2)", sp.simplify(sp.integrate(hb**2 * sp.diff(u0, x)**2, (x, -sp.oo, sp.oo)) - hb**2 / (2 * x0**2)) == 0)
gg = sum(sp.diff(R, q) * sp.diff(S, q) for q in XYZ); s2 = sum(sp.diff(S, q)**2 for q in XYZ)
lhs = -hb**2 / (2 * m) * (lap(R) + 2 * I / hb * gg - R * s2 / hb**2 + I / hb * R * lap(S)) + R * Vr
rhs = I * hb * (sp.diff(R, t) + I / hb * R * sp.diff(S, t))
ok("10절 (2.200) 왼쪽", zero((-hb**2 / (2 * m) * lap(ps) + Vr * ps) / e - lhs))
ok("10절 (2.200) 오른쪽", zero(I * hb * sp.diff(ps, t) / e - rhs))
ok("10절 실수부 = R[∂S/∂t + |∇S|²/2m + V − ħ²∇²R/2mR]", zero(sp.expand(lhs - rhs).subs(I, 0) - R * (sp.diff(S, t) + s2 / (2 * m) + Vr) + hb**2 / (2 * m) * lap(R)))
im = sp.expand((lhs - rhs - R * (sp.diff(S, t) + s2 / (2 * m) + Vr) + hb**2 / (2 * m) * lap(R)) / I)
ok("10절 허수부 = −(ħ/2R)[∂ρ/∂t + ∇·(ρ∇S/m)]", zero(im + hb / (2 * R) * (sp.diff(R**2, t) + div([R**2 * c / m for c in gS]))))
sx = sp.Function("s", positive=True)(x)                            # 1차원 stationary: s = S'
amp = sx**sp.Rational(-1, 2)
ok("10절 √ρ ∝ S'^(-1/2) 이면 (√ρ)''/√ρ = ¾(S''/S')² − ½S'''/S'", zero(sp.diff(amp, x, 2) / amp - sp.Rational(3, 4) * (sp.diff(sx, x) / sx)**2 + sp.diff(sx, x, 2) / (2 * sx)))
ok("10절 ∇(|∇S|²/2m) = (∇S·∇)∇S/m", zero(sp.diff(s2 / (2 * m), x) - sum(sp.diff(S, q) * sp.diff(S, q, x) for q in XYZ) / m))
gr, En0, px = sp.symbols("g E p_x", positive=True)                 # 고르게 당기는 힘
py2 = 2 * m * (En0 - m * gr * y) - px**2
W = px * x - py2**sp.Rational(3, 2) / (3 * m**2 * gr)
ok("10절 W = p_x x − p_y³/3m²g 가 |∇W|²/2m + mgy = E 를 만족", zero((sp.diff(W, x)**2 + sp.diff(W, y)**2) / (2 * m) + m * gr * y - En0))
ok("10절 ∂W/∂y = p_y", zero(sp.diff(W, y) - sp.sqrt(py2)))

# ------------------------------------------------------------ 2.28
ok("2.28 c_n = √(2/L) sin(nπ/2), 홀수에서 (−1)^((n−1)/2)", all(sp.sin(n * pi / 2) == ((-1)**((n - 1) // 2) if n % 2 else 0) for n in range(1, 20)))
ok("2.28 홀수 n 이면 n² − 1 이 8의 배수", all((n * n - 1) % 8 == 0 for n in range(1, 200, 2)))
ok("2.28 되돌아오는 시간 2πħ/8E1 = mL²/2πħ", sp.simplify(2 * pi * hb / (8 * En(1)) - m * L**2 / (2 * pi * hb)) == 0)
xs_ = np.linspace(0.01, .99, 60); tau = 1 / (2 * np.pi)
wave = lambda q, s: sum((-1)**((n - 1) // 2) * np.sin(n * np.pi * q) * np.exp(-1j * n * n * np.pi**2 / 2 * s) for n in range(1, 60, 2))
ok("2.28 t = mL²/2πħ 에서 |ψ| 가 처음으로 돌아온다", np.allclose(abs(wave(xs_, tau + .0137)), abs(wave(xs_, .0137)), atol=1e-8))
eps = 0.02                                                         # 폭이 좁은 packet 으로 잰 확률
pn = [2 * eps * 0 + quad(lambda q: np.sqrt(2) * np.sin(n * np.pi * q) * (np.pi * eps**2)**-.25 * np.exp(-(q - .5)**2 / (2 * eps**2)), 0, 1, points=[.5], limit=200)[0]**2 for n in range(1, 8)]
print("      좁은 Gaussian(폭 0.02L)의 P_n/P_1:", [round(q / pn[0], 4) for q in pn])
ok("2.28 짝수 n 은 0, 낮은 홀수 n 은 거의 같다", max(pn[1::2]) < 1e-12 and pn[4] / pn[0] > .9)

# ------------------------------------------------------------ 2.29
nu, X = sp.symbols("nu0 X", positive=True)
kp = m * nu / hb**2
f = sp.sqrt(kp) * sp.exp(-kp * X)
T_ = hb**2 / (2 * m) * 2 * sp.integrate(sp.diff(f, X)**2, (X, 0, sp.oo)); V_ = -nu * f.subs(X, 0)**2
ok("2.29 <T> = mν0²/2ħ², <V> = −mν0²/ħ²", sp.simplify(T_ - m * nu**2 / (2 * hb**2)) == 0 and sp.simplify(V_ + m * nu**2 / hb**2) == 0)
ok("2.29 <T> + <V> = −mν0²/2ħ²", sp.simplify(T_ + V_ + m * nu**2 / (2 * hb**2)) == 0)
# 폭 2a, 깊이 ν0/2a 인 우물을 좁힌다 (ħ = m = ν0 = 1, 답은 −1/2)
seq = []
for a_ in (.5, .1, .01, .001):
    V0 = 1 / (2 * a_); z0 = np.sqrt(2 * V0) * a_
    l = levels(z0); seq.append((a_, len(l), l[0][0] * V0))
print("      좁은 우물:", seq)
ok("2.29 좁은 우물의 극한 E → −1/2, bound state 는 하나", abs(seq[-1][2] + .5) < 1e-2 and all(s[1] == 1 for s in seq))

# ------------------------------------------------------------ 2.39
from sympy.physics.hydrogen import R_nl
r, th = sp.symbols("r theta", positive=True); phi = sp.symbols("phi", real=True)
a0, me, c, ec = sp.symbols("a0 m_e c e", positive=True)
psi = -r / (8 * sp.sqrt(pi) * a0**sp.Rational(5, 2)) * sp.exp(-r / (2 * a0)) * sp.sin(th) * sp.exp(I * phi)
Y11 = -sp.sqrt(3 / (8 * pi)) * sp.sin(th) * sp.exp(I * phi)
R21 = (1 / (2 * a0))**sp.Rational(3, 2) * r / (sp.sqrt(3) * a0) * sp.exp(-r / (2 * a0))
ok("2.39 ψ_211 의 꼴", sp.simplify(psi - R21 * Y11) == 0)
d = sp.simplify(psi * sp.conjugate(psi))
vol = lambda F: sp.integrate(sp.integrate(F * r**2 * sp.sin(th), (r, 0, sp.oo)), (th, 0, pi)) * 2 * pi
ok("2.39 ψ_211 normalization", sp.simplify(vol(d) - 1) == 0)
jf = hb * d / (me * r * sp.sin(th))
ok("2.39 m_e∫ r sinθ j_φ d³x = ħ", sp.simplify(vol(me * r * sp.sin(th) * jf) - hb) == 0)
ok("2.39 ψ_211 의 j 는 θ = π/2, r = a0 에서 가장 크다", sp.solve(sp.diff(jf.subs(th, pi / 2), r), r) == [a0])
print("      j_max =", sp.simplify(jf.subs({th: pi / 2, r: a0})))

sys.exit("틀린 것: " + ", ".join(BAD) if BAD else print("모두 맞다"))
