#!/usr/bin/env python3
"""OMEGA-ISOP RL-027 N2-C.1 rational interval core (research implementation).

All finite endpoints are exact fractions. Logarithms are enclosed by a
rational atanh series with an explicit positive remainder bound. No float
input or floating-point arithmetic is accepted.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Tuple

Q = Fraction


def as_q(value) -> Q:
    if isinstance(value, bool) or isinstance(value, float):
        raise TypeError("float and bool inputs are forbidden")
    if isinstance(value, Q):
        return value
    if isinstance(value, int):
        return Q(value)
    if isinstance(value, str):
        return Q(value)
    raise TypeError("expected int, Fraction, or exact rational string")


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __post_init__(self):
        if not isinstance(self.lo, Q) or not isinstance(self.hi, Q):
            raise TypeError("interval endpoints must be exact Fractions")
        if self.lo > self.hi:
            raise ValueError("reversed interval")

    @staticmethod
    def point(value) -> "Interval":
        q = as_q(value)
        return Interval(q, q)

    def __add__(self, other) -> "Interval":
        b = as_interval(other)
        return Interval(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other) -> "Interval":
        return self + (-as_interval(other))

    def __rsub__(self, other) -> "Interval":
        return as_interval(other) - self

    def __mul__(self, other) -> "Interval":
        b = as_interval(other)
        products = (self.lo*b.lo, self.lo*b.hi,
                    self.hi*b.lo, self.hi*b.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def reciprocal(self) -> "Interval":
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("divisor interval contains zero")
        return Interval(1/self.hi, 1/self.lo)

    def __truediv__(self, other) -> "Interval":
        return self * as_interval(other).reciprocal()

    def __rtruediv__(self, other) -> "Interval":
        return as_interval(other) / self


def as_interval(value) -> Interval:
    if isinstance(value, Interval):
        return value
    return Interval.point(value)


def _pow2(k: int) -> Q:
    return Q(1 << k) if k >= 0 else Q(1, 1 << (-k))


def ln_m_interval(m: Q, terms: int) -> Interval:
    """Enclose ln(m), 1<=m<=2, by the atanh series and exact tail bound."""
    if not isinstance(terms, int) or isinstance(terms, bool) or terms < 1:
        raise ValueError("terms must be a positive integer")
    if not Q(1) <= m <= Q(2):
        raise ValueError("scaled logarithm argument must lie in [1,2]")
    z = (m - 1) / (m + 1)
    z2 = z*z
    term = z
    partial = Q(0)
    for j in range(terms):
        partial += term / (2*j + 1)
        term *= z2
    lower = 2*partial
    # After the loop, term = z^(2*terms+1).
    remainder = (2*term) / Q(2*terms + 1) / (1-z2) if z else Q(0)
    return Interval(lower, lower + remainder)


def ln_point(value, terms: int, ln2_cache: Dict[int, Interval] | None = None) -> Interval:
    """Outward rational enclosure of ln(q) for one exact positive rational q."""
    q = as_q(value)
    if q <= 0:
        raise ValueError("ln requires a strictly positive rational")
    if not isinstance(terms, int) or isinstance(terms, bool) or terms < 1:
        raise ValueError("terms must be a positive integer")
    if q == 1:
        return Interval(Q(0), Q(0))
    # Determine k exactly so q=2^k*m with 1<=m<2.
    k = q.numerator.bit_length() - q.denominator.bit_length()
    while q < _pow2(k):
        k -= 1
    while q >= _pow2(k+1):
        k += 1
    m = q / _pow2(k)
    if ln2_cache is None:
        ln2_cache = {}
    if terms not in ln2_cache:
        # ln(2) is evaluated directly with z=1/3, without recursion.
        ln2_cache[terms] = ln_m_interval(Q(2), terms)
    return k*ln2_cache[terms] + ln_m_interval(m, terms)


def ln_interval(value: Interval, terms: int,
                ln2_cache: Dict[int, Interval] | None = None) -> Interval:
    if value.lo <= 0:
        raise ValueError("ln interval must be strictly positive")
    lo = ln_point(value.lo, terms, ln2_cache).lo
    hi = ln_point(value.hi, terms, ln2_cache).hi
    return Interval(lo, hi)


def h_point(x, terms: int, ln2_cache=None) -> Interval:
    x = as_q(x)
    if not Q(0) <= x <= Q(1):
        raise ValueError("binary entropy argument must lie in [0,1]")
    if x == 0 or x == 1:
        return Interval(Q(0), Q(0))
    return (-x)*ln_point(x, terms, ln2_cache) \
           -(1-x)*ln_point(1-x, terms, ln2_cache)


def h_interval(x: Interval, terms: int,
               ln2_cache=None) -> Interval:
    """Exact-range enclosure for binary entropy on a rational interval."""
    if x.lo < 0 or x.hi > 1:
        raise ValueError("binary entropy interval must lie in [0,1]")
    ha = h_point(x.lo, terms, ln2_cache)
    hb = h_point(x.hi, terms, ln2_cache)
    lower = min(ha.lo, hb.lo)
    if x.lo <= Q(1, 2) <= x.hi:
        upper = ln_point(Q(2), terms, ln2_cache).hi
    else:
        upper = max(ha.hi, hb.hi)
    return Interval(lower, upper)


def f_point(d: int, x, terms: int,
            ln2_cache: Dict[int, Interval] | None = None) -> Interval:
    """Outward enclosure of f_d(x) at a rational x in [1/d,1]."""
    x = as_q(x)
    if not isinstance(d, int) or isinstance(d, bool) or d < 3:
        raise ValueError("d must be an integer >=3")
    if not Q(1, d) <= x <= Q(1):
        raise ValueError("f_d argument must lie in [1/d,1]")
    if x == Q(1, d):
        return ln_point(Q(d), terms, ln2_cache)
    if x == 1:
        return Interval(Q(0), Q(0))
    n = d-1
    return h_point(x, terms, ln2_cache) \
           +(1-x)*ln_point(Q(n), terms, ln2_cache)


def f_interval(d: int, x: Interval, terms: int,
               ln2_cache=None) -> Interval:
    """Monotone range enclosure f_d([a,b])=[f_d(b),f_d(a)]."""
    if not isinstance(d, int) or isinstance(d, bool) or d < 3:
        raise ValueError("d must be an integer >=3")
    if x.lo < Q(1, d) or x.hi > 1:
        raise ValueError("f_d interval must lie in [1/d,1]")
    fb = f_point(d, x.hi, terms, ln2_cache)
    fa = f_point(d, x.lo, terms, ln2_cache)
    return Interval(fb.lo, fa.hi)


def _filter_root_intervals(d: int, target: Q,
                           intervals: List[Tuple[Q, Q]],
                           terms: int,
                           cache: Dict[Tuple[Q, int], Interval],
                           ln2_cache: Dict[int, Interval]) -> List[Tuple[Q, Q]]:
    """Keep every interval whose certified monotone image may contain target."""
    kept = []
    for a, b in intervals:
        ka, kb = (a, terms), (b, terms)
        if ka not in cache:
            cache[ka] = f_point(d, a, terms, ln2_cache)
        if kb not in cache:
            cache[kb] = f_point(d, b, terms, ln2_cache)
        fa, fb = cache[ka], cache[kb]
        # Since f_d decreases, f_d([a,b])=[f_d(b),f_d(a)].
        if fb.lo > target or fa.hi < target:
            continue
        kept.append((a, b))
    return kept


def _hull(intervals: List[Tuple[Q, Q]]) -> Tuple[Q, Q]:
    if not intervals:
        raise ArithmeticError("root isolator discarded every interval")
    return min(a for a, _ in intervals), max(b for _, b in intervals)


def isolate_root(d: int, target, width, base_terms: int):
    """Isolate the unique root f_d(x)=target in (1/d,1).

    Retains all possibly-root-containing intervals. Precision increases by
    one at each subdivision level. No fixed precision or iteration cap is used.
    """
    target, width = as_q(target), as_q(width)
    if not isinstance(d, int) or isinstance(d, bool) or d < 3:
        raise ValueError("d must be an integer >=3")
    if not isinstance(base_terms, int) or isinstance(base_terms, bool) or base_terms < 1:
        raise ValueError("base_terms must be a positive integer")
    if width <= 0:
        raise ValueError("root width must be positive")
    if target <= 0:
        raise ValueError("root target must be positive")
    # Reject an out-of-domain rational target before starting subdivision.
    domain_terms = base_terms
    while True:
        ln_d = ln_point(Q(d), domain_terms, {})
        if target < ln_d.lo:
            break
        if target > ln_d.hi:
            raise ValueError("root target must be strictly below ln(d)")
        domain_terms *= 2
    intervals = [(Q(1, d), Q(1))]
    cache: Dict[Tuple[Q, int], Interval] = {}
    ln2_cache: Dict[int, Interval] = {}
    level = 0
    while True:
        terms = base_terms + level
        kept = _filter_root_intervals(d, target, intervals, terms,
                                      cache, ln2_cache)
        lo, hi = _hull(kept)
        if hi-lo <= width and lo > Q(1, d) and hi < 1:
            return Interval(lo, hi), terms, level+1
        next_intervals = []
        for a, b in kept:
            mid = (a+b)/2
            next_intervals.append((a, mid))
            next_intervals.append((mid, b))
        intervals = next_intervals
        level += 1


def isolate_roots_and_tuple(d: int, kappa, width, initial_terms: int = 8):
    """Isolate x0 and xmin, including ln(d) uncertainty, in one input run."""
    if not isinstance(d, int) or isinstance(d, bool) or d < 3:
        raise ValueError("d must be an integer >=3")
    kappa, width = as_q(kappa), as_q(width)
    if kappa <= 0 or width <= 0:
        raise ValueError("kappa and requested width must be positive")
    if not isinstance(initial_terms, int) or isinstance(initial_terms, bool) or initial_terms < 1:
        raise ValueError("initial_terms must be a positive integer")
    s0 = kappa/2
    attempt = 0
    while True:
        base_terms = initial_terms*(2**attempt)
        ln_d = ln_point(Q(d), base_terms, {})
        if s0 > ln_d.hi:
            raise ValueError("input outside domain: kappa > 2*ln(d)")
        if not s0 < ln_d.lo:
            attempt += 1
            continue
        s1_lo = (s0+ln_d.lo)/2
        s1_hi = (s0+ln_d.hi)/2
        # Prove both rational endpoint targets are strictly below ln(d).
        if not s1_hi < ln_d.lo:
            attempt += 1
            continue
        root_width = width/4
        x0, n0, lev0 = isolate_root(d, s0, root_width, base_terms)
        x_at_s1_hi, n_hi, lev_hi = isolate_root(d, s1_hi, root_width, base_terms)
        x_at_s1_lo, n_lo, lev_lo = isolate_root(d, s1_lo, root_width, base_terms)
        # f_d decreases: higher target -> lower root.
        xmin = Interval(x_at_s1_hi.lo, x_at_s1_lo.hi)
        if xmin.hi-xmin.lo <= width and xmin.lo > Q(1, d) and xmin.hi < 1:
            return {
                "d": d, "n": d-1, "kappa": kappa, "s0": s0,
                "ln_d": ln_d, "s1": Interval(s1_lo, s1_hi),
                "x0": x0, "xmin": xmin,
                "root_s1_hi": x_at_s1_hi, "root_s1_lo": x_at_s1_lo,
                "base_terms": base_terms,
                "max_terms": max(n0, n_hi, n_lo),
                "levels": (lev0, lev_hi, lev_lo),
                "attempt": attempt,
            }
        # The ln(d)-induced spread dominates: refine ln(d) and restart.
        attempt += 1


def _M_at_R(R: Q, terms: int, ln2_cache) -> Interval:
    if R <= 1:
        raise ValueError("M(R) requires R>1")
    log_R = ln_point(R, terms, ln2_cache)
    return Interval(R-1-log_R.hi, R-1-log_R.lo)


def evaluate_joint_tuple(roots: dict, initial_terms: int | None = None) -> dict:
    """Evaluate one jointly conservative rational tuple from certified roots."""
    d, n = roots["d"], roots["n"]
    x0, xmin = roots["x0"], roots["xmin"]
    terms = initial_terms or (roots["max_terms"]+8)
    while True:
        ln2_cache: Dict[int, Interval] = {}
        R0_lo = Q(n)*x0.lo/(1-x0.lo)
        R0_hi = Q(n)*x0.hi/(1-x0.hi)
        Rm_lo = Q(n)*xmin.lo/(1-xmin.lo)
        Rm_hi = Q(n)*xmin.hi/(1-xmin.hi)

        L0_lo = ln_point(R0_lo, terms, ln2_cache)
        L0_hi = ln_point(R0_hi, terms, ln2_cache)
        Lmax = Interval(L0_lo.lo, L0_hi.hi)
        Lm_lo = ln_point(Rm_lo, terms, ln2_cache)
        Lm_hi = ln_point(Rm_hi, terms, ln2_cache)
        M_lo = _M_at_R(Rm_lo, terms, ln2_cache)
        M_hi = _M_at_R(Rm_hi, terms, ln2_cache)

        # Strict positivity is required before forming quotient bounds.
        if M_lo.lo > 0 and Lm_lo.lo > 0 and Lmax.lo > 0:
            break
        terms *= 2

    # q(R)=M(R)/ln(R) is strictly increasing for R>1.
    rho_lo = M_lo.lo/Lm_lo.hi/Q(2*n)
    rho_hi = M_hi.hi/Lm_hi.lo/Q(2*n)
    rho0 = Interval(rho_lo, rho_hi)

    C = Interval(Q(2)*(1+n*rho0.lo)/n,
                 Q(2)*(1+n*rho0.hi)/n)

    # g(x)=(1-x)M(R(x))/n is strictly increasing for x>1/d.
    c0 = Interval((1-xmin.lo)*M_lo.lo/n,
                  (1-xmin.hi)*M_hi.hi/n)

    A = Interval((xmin.lo-Q(1, d))/2,
                 (xmin.hi-Q(1, d))/2)

    # Both denominator bounds are positive.
    B = Interval(
        c0.lo/(2*(Q(2*d, n)+C.hi*Lmax.hi)),
        c0.hi/(2*(Q(2*d, n)+C.lo*Lmax.lo)),
    )

    E = Interval(
        rho0.lo*rho0.lo*(1-x0.hi)/(2*Lmax.hi),
        rho0.hi*rho0.hi*(1-x0.lo)/(2*Lmax.lo),
    )

    r0 = Interval(min(A.lo, B.lo, E.lo),
                  min(A.hi, B.hi, E.hi))

    # Explicit exact-rational proof tuple. For the lower B bound, both
    # denominator factors must use upper endpoints: C.hi and Lmax.hi.
    rho0_r = rho0.lo
    C_upper_r = C.hi
    c0_r = c0.lo
    Lmax_r = Lmax.hi
    x0_r = x0.hi
    xmin_r = xmin.lo

    A_r = (xmin_r-Q(1, d))/2
    B_r = c0_r/(2*(Q(2*d, n)+C_upper_r*Lmax_r))
    E_r = rho0_r*rho0_r*(1-x0_r)/(2*Lmax_r)
    r0_r = r0.lo

    if r0_r != min(A_r, B_r, E_r):
        raise AssertionError("proof tuple does not reproduce the conservative r0 lower bound")
    if not (r0_r <= A_r and r0_r <= B_r and r0_r <= E_r):
        raise AssertionError("proof tuple lower-bound inequalities failed")

    proof_tuple = {
        "rho0_lower": rho0_r,
        "C_upper": C_upper_r,
        "c0_lower": c0_r,
        "Lmax_upper": Lmax_r,
        "x0_upper": x0_r,
        "xmin_lower": xmin_r,
        "A_lower": A_r,
        "B_lower": B_r,
        "E_lower": E_r,
        "r0_lower": r0_r,
    }

    return {
        "R0": Interval(R0_lo, R0_hi),
        "Rm": Interval(Rm_lo, Rm_hi),
        "Lmax": Lmax, "rho0": rho0, "C": C, "c0": c0,
        "A": A, "B": B, "E": E, "r0": r0,
        "proof_tuple": proof_tuple,
        "evaluation_terms": terms,
    }


def _decimal_bound(q: Q, places: int, upward: bool) -> str:
    """Finite-decimal rational rounded outward using integer arithmetic only."""
    scale = 10**places
    scaled = q*scale
    if upward:
        integer = -((-scaled.numerator)//scaled.denominator)
    else:
        integer = scaled.numerator//scaled.denominator
    sign = "-" if integer < 0 else ""
    digits = str(abs(integer)).rjust(places+1, "0")
    if places == 0:
        return sign+digits
    return sign+digits[:-places]+"."+digits[-places:]


def _interval_json(x: Interval, places: int = 24) -> dict:
    # The displayed finite decimals are themselves exact rational bounds.
    return {"lo": _decimal_bound(x.lo, places, False),
            "hi": _decimal_bound(x.hi, places, True),
            "decimal_places": places}


def _int_to_decimal_string(value: int) -> str:
    """Convert an arbitrary-size integer without Python's int-to-str digit cap."""
    if value == 0:
        return "0"
    sign = "-" if value < 0 else ""
    value = abs(value)
    base = 10**9
    chunks = []
    while value:
        value, remainder = divmod(value, base)
        chunks.append(remainder)
    return sign + str(chunks[-1]) + "".join(f"{part:09d}" for part in reversed(chunks[:-1]))


def _fraction_to_string(value: Q) -> str:
    """Serialize an exact Fraction without the interpreter's decimal digit limit."""
    numerator = _int_to_decimal_string(value.numerator)
    if value.denominator == 1:
        return numerator
    return numerator + "/" + _int_to_decimal_string(value.denominator)


def run_benchmark_d3_kappa1() -> dict:
    """Check containment inside the archived N2-B.3 decimal intervals."""
    roots = isolate_roots_and_tuple(3, Q(1), Q(1, 10**15))
    vals = evaluate_joint_tuple(roots)
    expected = {
        "xmin": Interval(Q(712419831318, 10**12), Q(712419831319, 10**12)),
        "x0": Interval(Q(860797884196, 10**12), Q(860797884197, 10**12)),
        "rho0": Interval(Q(367782695912, 10**12), Q(367782695913, 10**12)),
        "C": Interval(Q(1735565391824, 10**12), Q(1735565391825, 10**12)),
        "Lmax": Interval(Q(2515079964491, 10**12), Q(2515079964492, 10**12)),
        "c0": Interval(Q(338520553649, 10**12), Q(338520648391, 10**12)),
        "r0": Interval(Q(3743230984, 10**12), Q(3743230985, 10**12)),
    }
    actual = {"xmin": roots["xmin"], "x0": roots["x0"],
              "rho0": vals["rho0"], "C": vals["C"],
              "Lmax": vals["Lmax"], "c0": vals["c0"], "r0": vals["r0"]}
    for key, old in expected.items():
        new = actual[key]
        if not (old.lo <= new.lo <= new.hi <= old.hi):
            raise AssertionError(f"{key} interval not contained in archived N2-B.3 interval")
    return {"status": "PASS", "scope": "d=3,kappa=1 only",
            "roots": {k: _interval_json(roots[k]) for k in ("x0", "xmin")},
            "tuple": {k: _interval_json(vals[k]) for k in
                      ("rho0", "C", "Lmax", "c0", "A", "B", "E", "r0")},
            "proof_tuple": {k: _fraction_to_string(v) for k, v in vals["proof_tuple"].items()},
            "precision": {"base_terms": roots["base_terms"],
                          "max_root_terms": roots["max_terms"],
                          "tuple_terms": vals["evaluation_terms"]}}


def run_near_boundary_stress_test() -> dict:
    """Stress root isolation near kappa=2*ln(3); not a general benchmark."""
    kappa = Q(2197224577336219382, 10**18)
    roots = isolate_roots_and_tuple(3, kappa, Q(1, 10**12))
    vals = evaluate_joint_tuple(roots)
    if not (roots["xmin"].lo > Q(1, 3) and vals["r0"].lo > 0):
        raise AssertionError("near-boundary strict positivity was not certified")
    return {"status": "PASS", "scope": "near-boundary stress test only",
            "kappa": str(kappa),
            "xmin": _interval_json(roots["xmin"]),
            "r0": _interval_json(vals["r0"]),
            "proof_tuple": {k: _fraction_to_string(v) for k, v in vals["proof_tuple"].items()},
            "base_terms": roots["base_terms"],
            "max_root_terms": roots["max_terms"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--d", type=int, default=3)
    parser.add_argument("--kappa", default="1", help="exact rational, e.g. 1 or 3/2")
    parser.add_argument("--width", default="1/1000000000000")
    parser.add_argument("--benchmark-d3-kappa1", action="store_true")
    parser.add_argument("--near-boundary-stress-test", action="store_true")
    args = parser.parse_args()
    if args.benchmark_d3_kappa1:
        print(json.dumps(run_benchmark_d3_kappa1(), indent=2))
        return
    if args.near_boundary_stress_test:
        print(json.dumps(run_near_boundary_stress_test(), indent=2))
        return
    roots = isolate_roots_and_tuple(args.d, as_q(args.kappa), as_q(args.width))
    vals = evaluate_joint_tuple(roots)
    output = {
        "status": "RESEARCH OUTPUT — NOT INDEPENDENTLY VERIFIED",
        "input": {"d": roots["d"], "n": roots["n"], "kappa": str(roots["kappa"])},
        "roots": {k: _interval_json(roots[k]) for k in ("ln_d", "s1", "x0", "xmin")},
        "tuple": {k: _interval_json(vals[k]) for k in
                  ("rho0", "C", "Lmax", "c0", "A", "B", "E", "r0")},
        "precision": {"base_terms": roots["base_terms"],
                      "max_root_terms": roots["max_terms"],
                      "tuple_terms": vals["evaluation_terms"]},
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
