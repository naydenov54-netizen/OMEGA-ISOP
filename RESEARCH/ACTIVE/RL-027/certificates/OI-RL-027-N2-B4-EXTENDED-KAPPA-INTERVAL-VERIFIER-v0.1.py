#!/usr/bin/env python3
"""Exact-rational interval certificate for the N2-B.4 extension kappa in [0.98, 2 ln(2)]."""
from fractions import Fraction as Q
from functools import lru_cache

N = 55
BISECTIONS = 55
SEGMENTS = 8
K_LO = Q(98, 100)
K_HI = Q(138629436112, 100000000000)  # strictly above 2 ln(2)

class I:
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(self.lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("reversed interval")
    def __add__(x, y):
        y = ii(y)
        return I(x.lo + y.lo, x.hi + y.hi)
    __radd__ = __add__
    def __neg__(x):
        return I(-x.hi, -x.lo)
    def __sub__(x, y):
        return x + (-ii(y))
    def __rsub__(x, y):
        return ii(y) - x
    def __mul__(x, y):
        y = ii(y)
        z = (x.lo*y.lo, x.lo*y.hi, x.hi*y.lo, x.hi*y.hi)
        return I(min(z), max(z))
    __rmul__ = __mul__
    def inv(x):
        if x.lo <= 0 <= x.hi:
            raise ZeroDivisionError("interval contains zero")
        return I(1/x.hi, 1/x.lo)
    def __truediv__(x, y):
        return x * ii(y).inv()
    def __rtruediv__(x, y):
        return ii(y) * x.inv()

def ii(x):
    return x if isinstance(x, I) else I(x)

@lru_cache(None)
def ln_m(m, terms=N):
    m = Q(m)
    if not Q(1) <= m <= Q(2):
        raise ValueError("ln_m input outside [1,2]")
    z = (m-1)/(m+1)
    z2 = z*z
    term, partial = z, Q(0)
    for j in range(terms):
        partial += term/Q(2*j+1)
        term *= z2
    remainder = 2*term/Q(2*terms+1)/(1-z2) if z else Q(0)
    return I(2*partial, 2*partial+remainder)

@lru_cache(None)
def lnq(q, terms=N):
    q = Q(q)
    if q <= 0:
        raise ValueError("ln requires positive rational")
    if q == 1:
        return I(0)
    k = q.numerator.bit_length() - q.denominator.bit_length()
    while q < Q(2)**k:
        k -= 1
    while q >= Q(2)**(k+1):
        k += 1
    a = ln_m(Q(2), terms)
    b = ln_m(q/Q(2)**k, terms)
    if k >= 0:
        return I(k*a.lo+b.lo, k*a.hi+b.hi)
    # Multiplication by a negative integer reverses interval endpoints.
    return I(k*a.hi+b.lo, k*a.lo+b.hi)

def iln(x):
    x = ii(x)
    if x.lo <= 0:
        raise ValueError("logarithm interval is not positive")
    return I(lnq(x.lo).lo, lnq(x.hi).hi)

def hq(x):
    x = Q(x)
    if x in (0, 1):
        return I(0)
    a, b = lnq(x), lnq(1-x)
    return I(-x*a.hi-(1-x)*b.hi, -x*a.lo-(1-x)*b.lo)

def f4q(x):
    x = Q(x)
    return hq(x) + (1-x)*lnq(3)

def root_point(target):
    target = Q(target)
    lo, hi = Q(1,4), Q(1)
    if not (f4q(lo).lo > target and f4q(hi).hi < target):
        raise ValueError("root target not bracketed")
    for _ in range(BISECTIONS):
        mid = (lo+hi)/2
        fm = f4q(mid)
        if fm.lo > target:
            lo = mid
        elif fm.hi < target:
            hi = mid
        else:
            raise ArithmeticError("unresolved midpoint sign; increase N/BISECTIONS")
    return I(lo, hi)

def root_target(target):
    target = ii(target)
    # f4 is strictly decreasing: larger target gives smaller root.
    a = root_point(target.hi)
    b = root_point(target.lo)
    return I(a.lo, b.hi)

def absmax(x):
    return max(abs(x.lo), abs(x.hi))

def parameter_box(ka, kb):
    K = I(ka, kb)
    ln2 = lnq(2)
    x0 = root_target(I(K.lo/2, K.hi/2))
    xm = root_target(I(K.lo/4+ln2.lo, K.hi/4+ln2.hi))

    # Implicit derivatives of f4(x0)=kappa/2 and
    # f4(xmin)=kappa/4+ln(2).
    fp0 = iln((1-x0)/(3*x0))
    fpm = iln((1-xm)/(3*xm))
    x0p = 1/(2*fp0)
    xmp = 1/(4*fpm)

    Rm = 3*xm/(1-xm)
    R0 = 3*x0/(1-x0)
    Lm = iln(Rm)
    L = iln(R0)
    M = Rm-1-Lm
    Rmp = 3*xmp/((1-xm)*(1-xm))
    Lmp = xmp/(xm*(1-xm))
    Mp = (1-1/Rm)*Rmp
    rho = M/(6*Lm)
    rhop = (Mp*Lm-M*Lmp)/(6*Lm*Lm)
    Lp = x0p/(x0*(1-x0))

    A = (xm-Q(1,4))/2
    c0 = (1-xm)*M/3
    C = 2*(1+3*rho)/3
    B = c0/(2*(Q(8,3)+C*L))
    E = rho*rho*(1-x0)/(2*L)
    Ep = E*(2*rhop/rho-x0p/(1-x0)-Lp/L)
    Delta_prime = x0p-xmp

    return {
        "x0":x0, "xm":xm, "x0p":x0p, "xmp":xmp,
        "rho":rho, "rhop":rhop, "A":A, "B":B,
        "E":E, "Ep":Ep, "Delta_prime":Delta_prime
    }

def main():
    ln2 = lnq(2)
    assert 2*ln2.hi < K_HI
    assert K_HI < Q(139,100)

    boxes = []
    for j in range(SEGMENTS):
        ka = K_LO + (K_HI-K_LO)*j/SEGMENTS
        kb = K_LO + (K_HI-K_LO)*(j+1)/SEGMENTS
        boxes.append(parameter_box(ka, kb))

    def lower(key):
        return min(b[key].lo for b in boxes)
    def upper(key):
        return max(b[key].hi for b in boxes)

    assert lower("x0") > Q(810,1000)
    assert upper("x0") < Q(883,1000)
    assert lower("xm") > Q(645,1000)
    assert absmax(I(lower("x0p"), upper("x0p"))) < Q(196,1000)
    assert absmax(I(lower("xmp"), upper("xmp"))) < Q(148,1000)
    assert absmax(I(lower("Ep"), upper("Ep"))) < Q(241,100000)
    assert upper("E") < Q(31,10000)

    gap_A_E = min((b["A"]-b["E"]).lo for b in boxes)
    gap_B_E = min((b["B"]-b["E"]).lo for b in boxes)
    assert gap_A_E > Q(19,100)
    assert gap_B_E > Q(23,1000)
    assert max(b["Delta_prime"].hi for b in boxes) < 0

    x0_lo = root_target(I(Q(98,200)))
    xm_lo = root_target(I(Q(98,400)+ln2.lo, Q(98,400)+ln2.hi))
    delta_at_lo = x0_lo-xm_lo
    x0_hi = root_target(ln2)
    xm_hi = root_target(I(3*ln2.lo/2, 3*ln2.hi/2))
    delta_at_hi = x0_hi-xm_hi
    assert delta_at_lo.hi < Q(182,1000)
    assert delta_at_hi.lo > Q(165,1000)

    assert f4q(Q(8107,10000)).lo > ln2.hi
    assert hq(Q(8076,10000)).hi < Q(49,100)
    assert lnq(Q(243,19)).lo > Q(5,2)
    assert lnq(Q(883,39)).hi < Q(10,3)
    assert lnq(Q(883,117)).hi < Q(203,100)
    assert lnq(Q(22,3)).hi < 2
    assert 2*ln2.hi < Q(7,5)

    G_kappa_bound = Q(879,1000)
    partial_kappa_g_bound = Q(1058,1000)
    coordinate_Lipschitz = Q(255,100)
    hausdorff_bound = Q(80,33)*partial_kappa_g_bound
    value_Lipschitz = G_kappa_bound + coordinate_Lipschitz*hausdorff_bound
    assert value_Lipschitz == Q(81613,11000)
    assert value_Lipschitz < Q(742,100)

    print("PASS: exact Fraction interval certificate")
    print("kappa slab: [0.98, 1.38629436112], containing [0.98, 2 ln(2)]")
    print("segments:", SEGMENTS, "atanh terms:", N, "root bisections:", BISECTIONS)
    print("x0:", float(lower("x0")), float(upper("x0")))
    print("xmin:", float(lower("xm")), float(upper("xm")))
    print("x0':", float(lower("x0p")), float(upper("x0p")))
    print("xmin':", float(lower("xmp")), float(upper("xmp")))
    print("E:", float(lower("E")), float(upper("E")))
    print("E':", float(lower("Ep")), float(upper("Ep")))
    print("A-E lower gap:", float(gap_A_E))
    print("B-E lower gap:", float(gap_B_E))
    print("Delta' upper:", float(max(b["Delta_prime"].hi for b in boxes)))
    print("Delta at kappa=0.98:", float(delta_at_lo.lo), float(delta_at_lo.hi))
    print("Delta at kappa=2 ln(2):", float(delta_at_hi.lo), float(delta_at_hi.hi))
    print("value-function Lipschitz coefficient:", value_Lipschitz,
          "=", float(value_Lipschitz))

if __name__ == "__main__":
    main()
