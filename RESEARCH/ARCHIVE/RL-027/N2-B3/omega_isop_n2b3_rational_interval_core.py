from fractions import Fraction as Q
import heapq

class I:
    """Closed rational interval [lo, hi]. All arithmetic is exact."""
    def __init__(self, lo, hi=None):
        self.lo = Q(lo)
        self.hi = Q(lo if hi is None else hi)
        if self.lo > self.hi:
            raise ValueError("Invalid interval")

    def __add__(a, b):
        b = asI(b)
        return I(a.lo + b.lo, a.hi + b.hi)
    __radd__ = __add__

    def __neg__(a):
        return I(-a.hi, -a.lo)

    def __sub__(a, b):
        return a + (-asI(b))

    def __rsub__(a, b):
        return asI(b) + (-a)

    def __mul__(a, b):
        b = asI(b)
        p = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
        return I(min(p), max(p))
    __rmul__ = __mul__

    def __truediv__(a, b):
        b = asI(b)
        if b.lo <= 0 <= b.hi:
            raise ZeroDivisionError("Interval denominator contains zero")
        if b.hi < 0:
            raise ValueError("This implementation expects positive denominators")
        return a * I(1/b.hi, 1/b.lo)

    def __rtruediv__(a, b):
        return asI(b) / a

    def sq(a):
        if a.lo >= 0:
            return I(a.lo*a.lo, a.hi*a.hi)
        if a.hi <= 0:
            return I(a.hi*a.hi, a.lo*a.lo)
        return I(0, max(a.lo*a.lo, a.hi*a.hi))


def asI(x):
    return x if isinstance(x, I) else I(x)


def ln_point(z, N=80):
    """
    Rigorous rational enclosure of ln(z), z>0.

    Scale z = 2^k*r with 1 <= r < 2.
    For w=(r-1)/(r+1):
      ln(r)=2*sum_{j=0}^N w^(2j+1)/(2j+1) + R
      0 <= R <= 2*w^(2N+3)/((2N+3)*(1-w^2)).
    ln(2) is enclosed by the same series with w=1/3.
    """
    z = Q(z)
    if z <= 0:
        raise ValueError("ln argument must be positive")

    k = 0
    r = z
    while r < 1:
        r *= 2
        k -= 1
    while r >= 2:
        r /= 2
        k += 1

    w = (r - 1) / (r + 1)
    w2 = w*w
    term = w
    partial = Q(0)
    for j in range(N + 1):
        partial += term / (2*j + 1)
        term *= w2

    rem = 2*term / ((2*N + 3)*(1 - w2))
    lr = I(2*partial, 2*partial + rem)

    if k == 0:
        return lr

    w2b = Q(1, 9)
    term = Q(1, 3)
    partial = Q(0)
    for j in range(N + 1):
        partial += term / (2*j + 1)
        term *= w2b
    rem2 = 2*term / ((2*N + 3)*(1 - w2b))
    l2 = I(2*partial, 2*partial + rem2)
    return lr + k*l2


def ln_interval(X, N=80):
    X = asI(X)
    if X.lo <= 0:
        raise ValueError("ln interval must be strictly positive")
    left = ln_point(X.lo, N)
    right = ln_point(X.hi, N)
    return I(left.lo, right.hi)


def binary_entropy(X, N=80):
    X = asI(X)
    if X.lo <= 0 or X.hi >= 1:
        raise ValueError("Entropy interval must lie inside (0,1)")
    return -(X*ln_interval(X, N)) - ((1-X)*ln_interval(1-X, N))


def f_point(x, N=80):
    X = I(Q(x))
    return binary_entropy(X, N) + (1-X)*ln_point(Q(2), N)


def isolate_x_for_s(s_interval, N=80, steps=100):
    """
    Isolate the unique x in [1/3,1] satisfying
      h(x)+(1-x)ln(2)=s.
    The function is strictly decreasing on (1/3,1).
    """
    lo, hi = Q(1, 3), Q(1)
    for _ in range(steps):
        mid = (lo + hi)/2
        fm = f_point(mid, N)
        if fm.lo > s_interval.hi:
            lo = mid       # f(mid)>s, hence mid<x*
        elif fm.hi < s_interval.lo:
            hi = mid       # f(mid)<s, hence mid>x*
        else:
            raise ArithmeticError(
                "Root comparison unresolved; increase N or use more precision"
            )
    return I(lo, hi)


def R_of(X):
    return 2*asI(X)/(1-asI(X))


def L_of(X, N=80):
    return ln_interval(R_of(X), N)


def M_of(X, N=80):
    R = R_of(X)
    return R - 1 - L_of(X, N)


def yM_of(X, N=80):
    X = asI(X)
    return ((1-X)/2) * M_of(X, N)


def certify_c0(xmin, x0, N=80, tolerance=Q(1, 10**7),
               max_splits=100000):
    """
    Certified 1D branch-and-bound for
      c0 = min_{x in [xmin,x0]} ((1-x)/2)*(R(x)-1-ln R(x)),
      R(x)=2x/(1-x).

    Each box gets a rigorous interval lower bound.
    Rational midpoint evaluations provide rigorous upper bounds.
    """
    def evaluate_box(a, b):
        value = yM_of(I(a, b), N)
        midpoint = (a+b)/2
        point_value = yM_of(I(midpoint), N)
        return value.lo, point_value.hi

    a0, b0 = xmin.lo, x0.hi
    first_lower, first_upper = evaluate_box(a0, b0)
    best_upper = first_upper

    heap = [(first_lower, 0, a0, b0)]
    serial = 1
    splits = 0

    while heap and best_upper - heap[0][0] > tolerance:
        if splits >= max_splits:
            raise RuntimeError("Branch-and-bound reached max_splits")
        _, _, a, b = heapq.heappop(heap)
        mid = (a+b)/2

        for aa, bb in ((a, mid), (mid, b)):
            lower, upper = evaluate_box(aa, bb)
            if upper < best_upper:
                best_upper = upper
            heapq.heappush(heap, (lower, serial, aa, bb))
            serial += 1
        splits += 1

    if not heap:
        global_lower = best_upper
    else:
        global_lower = heap[0][0]

    return I(global_lower, best_upper), splits


def min_interval(values):
    return I(min(v.lo for v in values), min(v.hi for v in values))


def decimal_enclosure(X, places=12):
    scale = 10**places
    lo = (X.lo.numerator*scale)//X.lo.denominator
    hi = (X.hi.numerator*scale + X.hi.denominator-1)//X.hi.denominator
    return (
        f"[{lo//scale}.{lo%scale:0{places}d}, "
        f"{hi//scale}.{hi%scale:0{places}d}]"
    )


def main():
    # Fixed N2-B.3 test:
    d = 3
    kappa = Q(1)
    n = d-1
    N = 80

    s0 = kappa/2
    ln3 = ln_point(Q(3), N)
    s1 = (I(s0) + ln3)/2

    x0 = isolate_x_for_s(I(s0), N=N, steps=100)
    xmin = isolate_x_for_s(s1, N=N, steps=100)

    # U2-audited endpoint formula:
    # rho0 = M(xmin)/(2*n*L(xmin)).
    L_at_xmin = L_of(xmin, N)
    M_at_xmin = M_of(xmin, N)
    rho0 = M_at_xmin/(2*n*L_at_xmin)

    # For d=3,n=2: C=2*(1+n*rho0)/n = 1+2*rho0.
    C = 2*(1+n*rho0)/n

    # U2-audited endpoint identity Lmax=L(x0).
    Lmax = L_of(x0, N)

    # c0 is NOT assumed to attain its minimum at an endpoint.
    c0, splits = certify_c0(xmin, x0, N=N)

    # Three candidates in the definition of r0.
    term1 = (xmin - Q(1, d))/2
    term2 = c0/(2*(Q(2*d, n) + C*Lmax))
    term3 = rho0.sq()*(1-x0)/(2*Lmax)
    r0 = min_interval((term1, term2, term3))

    results = {
        "s1": s1,
        "x_min": xmin,
        "x0": x0,
        "rho0": rho0,
        "C": C,
        "Lmax": Lmax,
        "c0": c0,
        "r0_candidate_1": term1,
        "r0_candidate_2": term2,
        "r0_candidate_3": term3,
        "r0": r0,
    }

    print("N2-B.3 / FIRST CERTIFIED MILESTONE")
    print("d=3, kappa=1, n=2, log-series N=80, root bisection=100")
    print(f"c0 branch-and-bound splits: {splits}")
    for name, value in results.items():
        print(f"{name} = {decimal_enclosure(value, 12)}")

    # Structural sanity checks, all performed on rational enclosures.
    assert xmin.lo > Q(1, 3)
    assert xmin.hi < x0.lo
    assert rho0.lo > 0
    assert c0.lo > 0
    assert r0.lo > 0
    assert r0.hi < term1.lo
    assert r0.hi < term2.lo


if __name__ == "__main__":
    main()
