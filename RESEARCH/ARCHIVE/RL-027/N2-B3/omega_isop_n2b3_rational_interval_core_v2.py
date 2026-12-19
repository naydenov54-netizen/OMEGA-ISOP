from fractions import Fraction as Q


class I:
    """Closed interval with exact rational endpoints."""
    def __init__(self, lo, hi=None):
        if isinstance(lo, float) or isinstance(hi, float):
            raise TypeError("Float input is forbidden; use int or Fraction")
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
    """Rigorous rational enclosure of ln(z), z>0, using atanh series."""
    z = Q(z)
    if z <= 0:
        raise ValueError("ln argument must be positive")
    if N < 0:
        raise ValueError("N must be nonnegative")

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
    rem = 2*term / ((2*N + 3)*(1-w2))
    lr = I(2*partial, 2*partial + rem)

    if k == 0:
        return lr

    w2b = Q(1, 9)
    term = Q(1, 3)
    partial = Q(0)
    for j in range(N + 1):
        partial += term / (2*j + 1)
        term *= w2b
    rem2 = 2*term / ((2*N + 3)*(1-w2b))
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


def f_point(x, n, N=80):
    """f_n(x)=h(x)+(1-x)ln(n), d=n+1."""
    X = I(Q(x))
    return binary_entropy(X, N) + (1-X)*ln_point(Q(n), N)


def isolate_x_for_s(s_interval, n, N=80, steps=120):
    """Enclose all roots x in [1/(n+1),1] for s in s_interval."""
    s_interval = asI(s_interval)
    d = n + 1
    if n < 2:
        raise ValueError("This envelope requires n>=2 (d>=3)")
    ln_d = ln_point(Q(d), N)
    if not (Q(0) < s_interval.lo and s_interval.hi < ln_d.lo):
        raise ValueError("Require 0 < s_interval < ln(d), strictly")

    lo, hi = Q(1, d), Q(1)
    for _ in range(steps):
        mid = (lo + hi)/2
        fm = f_point(mid, n, N)
        if fm.lo > s_interval.hi:
            lo = mid
        elif fm.hi < s_interval.lo:
            hi = mid
        else:
            raise ArithmeticError(
                "Root comparison unresolved; increase N or reduce steps"
            )
    return I(lo, hi)


def R_of(X, n):
    X = asI(X)
    return Q(n)*X/(1-X)


def L_of(X, n, N=80):
    return ln_interval(R_of(X, n), N)


def M_of(X, n, N=80):
    R = R_of(X, n)
    return R - 1 - L_of(X, n, N)


def yM_of(X, n, N=80):
    X = asI(X)
    return ((1-X)/Q(n))*M_of(X, n, N)


def min_interval(values):
    return I(min(v.lo for v in values), min(v.hi for v in values))


def decimal_enclosure(X, places=12):
    scale = 10**places
    lo = (X.lo.numerator*scale)//X.lo.denominator
    hi = (X.hi.numerator*scale + X.hi.denominator-1)//X.hi.denominator
    return (f"[{lo//scale}.{lo%scale:0{places}d}, "
            f"{hi//scale}.{hi%scale:0{places}d}]")


def main():
    # Fixed independent-audit configuration.
    d = 3
    n = d - 1
    kappa = Q(1)
    eta = Q(1, 1_000_000)  # Recorded test parameter; not used in this milestone.
    N = 80
    steps = 120

    s0 = kappa/2
    ln_d = ln_point(Q(d), N)
    s1 = (I(s0) + ln_d)/2

    x0 = isolate_x_for_s(I(s0), n=n, N=N, steps=steps)
    xmin = isolate_x_for_s(s1, n=n, N=N, steps=steps)

    L_at_xmin = L_of(xmin, n, N)
    M_at_xmin = M_of(xmin, n, N)
    rho0 = M_at_xmin/(2*n*L_at_xmin)
    C = 2*(1+n*rho0)/n
    Lmax = L_of(x0, n, N)

    # Analytic monotonicity: g'(x)=(d+L(x)-1/x)/n>0 for x>1/d.
    # Hence c0=min g(x)=g(x_min), with no B&B required.
    c0 = yM_of(xmin, n, N)

    term1 = (xmin - Q(1, d))/2
    term2 = c0/(2*(Q(2*d, n) + C*Lmax))
    term3 = rho0.sq()*(1-x0)/(2*Lmax)
    r0_interval = min_interval((term1, term2, term3))

    # One conservative rational tuple for downstream proofs.
    # Every chosen scalar is directed in the safe direction.
    rho0_r = rho0.lo
    C_r_upper = C.hi
    c0_r = c0.lo
    Lmax_r_upper = Lmax.hi
    x0_r_upper = x0.hi
    xmin_r_lower = xmin.lo

    r0_1_r = (xmin_r_lower - Q(1, d))/2
    r0_2_r = c0_r/(2*(Q(2*d, n) + C_r_upper*Lmax_r_upper))
    r0_3_r = rho0_r*rho0_r*(1-x0_r_upper)/(2*Lmax_r_upper)
    r0_r = min(r0_1_r, r0_2_r, r0_3_r)
    r0_certified = I(r0_r, r0_interval.hi)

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
        "r0": r0_certified,
    }

    print("N2-B.3 / RATIONAL INTERVAL CORE v2")
    print(f"d={d}, kappa={kappa}, eta={eta}, n={n}, N={N}, bisection={steps}")
    print("c0 method: analytic monotonicity, no branch-and-bound")
    for name, value in results.items():
        print(f"{name} = {decimal_enclosure(value, 12)}")

    print("\nCONSERVATIVE RATIONAL TUPLE (exact fractions)")
    tuple_values = {
        "rho0_lower": rho0_r,
        "C_upper": C_r_upper,
        "c0_lower": c0_r,
        "Lmax_upper": Lmax_r_upper,
        "x0_upper": x0_r_upper,
        "x_min_lower": xmin_r_lower,
        "r0_lower": r0_r,
    }
    for name, value in tuple_values.items():
        print(f"{name} = {decimal_enclosure(I(value), 12)} (exact Fraction retained internally)")

    # Assertions for the fixed test.
    assert xmin.lo > Q(1, d)
    assert xmin.hi < x0.lo
    assert rho0.lo > 0 and c0.lo > 0 and r0_certified.lo > 0
    assert r0_r <= r0_interval.lo
    assert r0_1_r >= r0_r and r0_2_r >= r0_r and r0_3_r >= r0_r
    assert r0_certified.lo <= r0_interval.lo <= r0_interval.hi

    # Guard against the exact invalid-root cases found in the audit.
    for invalid_s in (Q(0), Q(2), Q(11, 10)):
        try:
            isolate_x_for_s(I(invalid_s), n=n, N=N, steps=10)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Invalid entropy target was accepted: {invalid_s}")

    try:
        I(0.1)
    except TypeError:
        pass
    else:
        raise AssertionError("Float input was not rejected")


if __name__ == "__main__":
    main()
