from fractions import Fraction as Q
from math import isqrt

# Exact-rational interval verifier for the recovered D=3, KAPPA=1 cell.
# All proof assertions use Fraction arithmetic. Decimal output is diagnostic only.

N = 160
SCALE = 10**30

def I(x):
    return (Q(x), Q(x))

def add(A, B):
    return (A[0] + B[0], A[1] + B[1])

def sub(A, B):
    return (A[0] - B[1], A[1] - B[0])

def mul(A, B):
    v = (A[0]*B[0], A[0]*B[1], A[1]*B[0], A[1]*B[1])
    return (min(v), max(v))

def div(A, B):
    assert B[0] > 0
    return mul(A, (1/B[1], 1/B[0]))

def scale(A, k):
    return mul(A, I(k))

def sqr(A):
    assert A[0] >= 0
    return (A[0]**2, A[1]**2)

def sqrt_rational_bounds(x, scale10=SCALE):
    assert x >= 0
    k = isqrt((x.numerator * scale10 * scale10) // x.denominator)
    return (Q(k, scale10), Q(k+1, scale10))

def sqrt_iv(A):
    assert A[0] >= 0
    return (sqrt_rational_bounds(A[0])[0],
            sqrt_rational_bounds(A[1])[1])

def log_rational_bounds(x, terms=N):
    assert x > 0
    w = (x - 1) / (x + 1)
    partial = 2 * sum((w**(2*k+1))/Q(2*k+1) for k in range(terms))
    rem = 2 * abs(w)**(2*terms+1) / (Q(2*terms+1)*(1-w*w))
    return (partial-rem, partial+rem)

def log_iv(A):
    assert A[0] > 0
    return (log_rational_bounds(A[0])[0],
            log_rational_bounds(A[1])[1])

def entropy_rational_bounds(p):
    q = 1-p
    lp = log_rational_bounds(p)
    lq = log_rational_bounds(q)
    return (-p*lp[1]-q*lq[1], -p*lp[0]-q*lq[0])

def f_rational_point_bounds(p, ln2):
    return add(entropy_rational_bounds(p), scale(ln2, 1-p))

def F3_x_iv(X):
    one_minus_x = (1-X[1], 1-X[0])
    return add(sqr(X), scale(sqr(one_minus_x), Q(1,2)))

def dec(A, digits=14):
    return (f"{float(A[0]):.{digits}g}",
            f"{float(A[1]):.{digits}g}")

# Certified root brackets.
zL, zU = Q(80029,100000), Q(80030,100000)
xL, xU = Q(86079,100000), Q(86080,100000)
ln2 = log_rational_bounds(Q(2))
ln3 = log_rational_bounds(Q(3))

assert entropy_rational_bounds(zL)[0] > Q(1,2)
assert entropy_rational_bounds(zU)[1] < Q(1,2)
assert f_rational_point_bounds(xL, ln2)[0] > Q(1,2)
assert f_rational_point_bounds(xU, ln2)[1] < Q(1,2)

X = (xL, xU)
q0 = (1-xU, 1-xL)
a0 = scale(q0, Q(1,2))
assert xL > Q(2,3)

# h0=min((ln(3)-s0)/2,a0^2/16); certify the second branch.
s0 = Q(1,2)
h0_first = ((ln3[0]-s0)/2, (ln3[1]-s0)/2)
h0_second = scale(sqr(a0), Q(1,16))
assert h0_second[1] < h0_first[0]
h0 = h0_second
s1 = add(I(s0), h0)

# Root bracket for F_3(s0+h0).
x1L, x1U = Q(86067,100000), Q(86069,100000)
assert f_rational_point_bounds(x1L, ln2)[0] > s1[1]
assert f_rational_point_bounds(x1U, ln2)[1] < s1[0]
X1 = (x1L, x1U)

# Reconstruct the six entries defining rho.
R = div(scale(X, 2), q0)
lnR = log_iv(R)
gamma0 = mul(q0, sub(sub(R, I(1)), lnR))
t0 = div(lnR, q0)
H = log_iv(div(X, q0))  # max branch, since x0>2/3.
T1 = div(add(ln3, H), sqr(q0))
T2a = div(I(2), mul(X, sqr(q0)))
T2b = div(scale(add(ln3, H), 2), (q0[0]**3, q0[1]**3))
T2 = add(T2a, T2b)
C_lin = add(add(I(4), scale(T1, 8)), mul(sqr(q0), T2))
C_sqrt = mul(mul(sqr(q0), T1), sqrt_iv(scale(T1, 2)))

r1 = scale(sub(X, I(Q(1,3))), Q(1,2))
r2 = scale(X, Q(1,2))
r3 = div(t0, scale(T2, 2))
r4 = div(ln2, scale(T1, 2))
r5 = div(gamma0, scale(C_lin, 4))
r6 = sqr(div(gamma0, scale(C_sqrt, 4)))
rho_candidates = [r1,r2,r3,r4,r5,r6]

assert all(r[0] > 0 for r in rho_candidates)
assert r6[1] < min(r[0] for r in rho_candidates[:5])
rho = r6
assert rho[0] > Q("0.00003689")
assert rho[1] < Q("0.00003694")

# epsilon_M.
epsM1 = div(mul(a0, gamma0), I(16))
epsM2 = div(mul(sqr(a0), gamma0), scale(T1, 64))
assert epsM2[1] < epsM1[0]
epsM = epsM2

# epsilon_h=F_3(s0)-F_3(s0+h0).
eps_h = sub(F3_x_iv(X), F3_x_iv(X1))
assert eps_h[0] > Q("0.0001540")

# Substitute the certified local g-bound.
eps_loc = Q("0.0000028")
assert epsM[1] < eps_loc
assert epsM[1] < eps_h[0]
eps_cap = epsM
assert eps_cap[0] > Q("0.0000006187")
assert eps_cap[1] < Q("0.0000006191")

# c=(1-ln(2))/2 and the g-bound scalar checks.
c_iv = ((1-ln2[1])/2, (1-ln2[0])/2)
assert c_iv[0] > Q("0.153")
assert c_iv[1] < Q("0.154")
assert rho[1] < Q("0.000037")
assert rho[1] < Q("0.06")
assert c_iv[1]*rho[1] < Q("0.0000185") < Q(2,45)

# On s in [s0,s0+h0], x(s) lies in [0.86067,0.86080].
# |F_3'(s)|=(3*x-1)/ln(2*x/(1-x)) > 1/2:
# numerator > 1.58201; denominator < ln(16) < 2.8.
# Hence eta(epsilon) <= 2*epsilon for 0<=epsilon<=epsilon_cap<epsilon_h.
# At epsilon_cap= a0^2*gamma0/(64*T1), Omega simplifies exactly.
Omega_cap = add(scale(a0, Q(1,4)), div(sqr(a0), scale(T1, 16)))
sqrt_2eps = sqrt_iv(scale(eps_cap, 2))
factor = add(I(1), div(I(2), a0))
Psi_upper = add(Omega_cap, scale(mul(sqrt_2eps, factor), 2))
assert Psi_upper[1] < Q("0.0836")

if __name__ == "__main__":
    print("zc: 0.80029 < zc < 0.80030")
    print("x0: 0.86079 < x0 < 0.86080")
    print("a0:", dec(a0))
    print("gamma0:", dec(gamma0))
    print("T1:", dec(T1))
    print("T2:", dec(T2))
    print("rho candidates:")
    for i, candidate in enumerate(rho_candidates, 1):
        print(i, dec(candidate))
    print("epsilon_M candidate 1:", dec(epsM1))
    print("epsilon_M candidate 2:", dec(epsM2))
    print("epsilon_h:", dec(eps_h))
    print("epsilon_loc:", eps_loc)
    print("epsilon_cap:", dec(eps_cap))
    print("Omega_cap:", dec(Omega_cap))
    print("Psi upper:", dec(Psi_upper))
    print("ALL EXACT-RATIONAL ASSERTIONS: PASS")
