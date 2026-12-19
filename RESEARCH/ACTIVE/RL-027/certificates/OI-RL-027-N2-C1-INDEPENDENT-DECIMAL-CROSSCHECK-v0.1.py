#!/usr/bin/env python3
"""Independent high-precision cross-check for the N2-C.1 v0.2 proof-tuples.

This is deliberately NOT a second rational interval implementation and
does NOT certify interval enclosure. It independently solves the two
scalar root equations with Decimal, evaluates the endpoint constants,
and checks that the results lie inside the archived decimal intervals.
Exact proof-tuple identities are checked separately with Fraction.

Run from repository root:
  python RESEARCH/ACTIVE/RL-027/certificates/OI-RL-027-N2-C1-INDEPENDENT-DECIMAL-CROSSCHECK-v0.1.py

Python 3.11+ is required for Decimal.ln().
"""
from __future__ import annotations

import json
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

ARTIFACT = Path(
    "RESEARCH/ACTIVE/RL-027/certificates/"
    "OI-RL-027-N2-C1-v0.2-EXACT-PROOF-TUPLES.json"
)
EXPECTED_CASES = {
    "d3_kappa1", "d3_near_boundary", "d4_kappa1",
    "d8_kappa1e-6", "d8_kappa1e-12",
    "d100_kappa1", "d100_kappa1e-12",
}
INTERVAL_KEYS = ("rho0", "C", "Lmax", "c0", "A", "B", "E", "r0")
TUPLE_KEYS = (
    "rho0_lower", "C_upper", "c0_lower", "Lmax_upper",
    "x0_upper", "xmin_lower", "A_lower", "B_lower",
    "E_lower", "r0_lower",
)


def D(value) -> Decimal:
    return Decimal(str(value))


def dec_interval_contains(interval: dict, value: Decimal) -> bool:
    return D(interval["lo"]) <= value <= D(interval["hi"])


def f_d(d: int, x: Decimal) -> Decimal:
    n = Decimal(d - 1)
    return -x*x.ln() - (1-x)*(1-x).ln() + (1-x)*n.ln()


def isolate_root_decimal(d: int, target: Decimal) -> Decimal:
    """Independent bisection; monotonicity is f'_d(x)<0 for x>1/d."""
    lo = Decimal(1) / Decimal(d)
    hi = Decimal(1)
    for _ in range(500):
        mid = (lo + hi) / 2
        if f_d(d, mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def exact_tuple_check(case: dict) -> None:
    p = case["proof_tuple"]
    if set(p) != set(TUPLE_KEYS):
        raise AssertionError("proof_tuple key set mismatch")
    q = {}
    for key in TUPLE_KEYS:
        raw = p[key]
        value = Fraction(raw)
        if str(value) != raw:
            raise AssertionError(f"non-canonical or unreduced rational: {key}")
        q[key] = value

    d = int(case["input"]["d"])
    n = d - 1
    A = (q["xmin_lower"] - Fraction(1, d)) / 2
    B = q["c0_lower"] / (
        2 * (Fraction(2*d, n) + q["C_upper"]*q["Lmax_upper"])
    )
    E = q["rho0_lower"]**2 * (1-q["x0_upper"]) / (
        2*q["Lmax_upper"]
    )
    if q["A_lower"] != A:
        raise AssertionError("A_lower identity failed")
    if q["B_lower"] != B:
        raise AssertionError("B_lower identity failed")
    if q["E_lower"] != E:
        raise AssertionError("E_lower identity failed")
    if q["r0_lower"] != min(A, B, E):
        raise AssertionError("r0_lower minimum identity failed")
    if not (q["r0_lower"] <= A and q["r0_lower"] <= B
            and q["r0_lower"] <= E):
        raise AssertionError("r0 lower-bound inequalities failed")


def decimal_case_check(name: str, case: dict) -> int:
    d = int(case["input"]["d"])
    kappa = D(Fraction(case["input"]["kappa"]).numerator) / D(
        Fraction(case["input"]["kappa"]).denominator
    )
    s0 = kappa / 2
    with localcontext() as ctx:
        ctx.prec = 120
        ln_d = Decimal(d).ln()
        s1 = (s0 + ln_d) / 2
        x0 = isolate_root_decimal(d, s0)
        xmin = isolate_root_decimal(d, s1)

        roots = case["roots"]
        if not dec_interval_contains(roots["x0"], x0):
            raise AssertionError(f"{name}: x0 outside archived interval")
        if not dec_interval_contains(roots["xmin"], xmin):
            raise AssertionError(f"{name}: xmin outside archived interval")

        n = Decimal(d - 1)
        R0 = n*x0/(1-x0)
        Rm = n*xmin/(1-xmin)
        Lmax = R0.ln()
        Lm = Rm.ln()
        M = Rm - 1 - Lm
        rho0 = M/(2*n*Lm)
        C = 2*(1+n*rho0)/n
        c0 = (1-xmin)*M/n
        A = (xmin-Decimal(1)/Decimal(d))/2
        B = c0/(2*(Decimal(2*d)/n+C*Lmax))
        E = rho0*rho0*(1-x0)/(2*Lmax)
        values = {
            "rho0": rho0, "C": C, "Lmax": Lmax, "c0": c0,
            "A": A, "B": B, "E": E, "r0": min(A, B, E),
        }
        for key in INTERVAL_KEYS:
            if not dec_interval_contains(case["intervals"][key], values[key]):
                raise AssertionError(f"{name}: {key} outside archived interval")
    exact_tuple_check(case)
    return 2 + len(INTERVAL_KEYS)


def main() -> None:
    if not ARTIFACT.is_file():
        raise FileNotFoundError(f"proof-tuple artifact not found: {ARTIFACT}")
    data = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    if set(data) != EXPECTED_CASES:
        raise AssertionError("case-name set differs from the seven archived cases")
    checks = sum(decimal_case_check(name, data[name]) for name in sorted(data))
    print("STATUS: PASS")
    print(f"CASES: {len(data)}")
    print(f"DECIMAL CONTAINMENT CHECKS: {checks} (14 roots + 56 constants)")
    print("EXACT PROOF-TUPLE CASES: 7")
    print("SCOPE: independent numerical cross-check + exact tuple identities")
    print("LIMITATION: Decimal checks are not a rational interval proof.")


if __name__ == "__main__":
    main()
