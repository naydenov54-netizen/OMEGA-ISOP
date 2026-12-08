#!/usr/bin/env python3
"""Exact-rational certificate for the scalar entropy inequalities in RL-027.

No floating-point arithmetic is used in any assertion. Decimal conversion is
only for human-readable output after all rational comparisons have passed.
"""

from fractions import Fraction
from decimal import Decimal, getcontext


getcontext().prec = 70


def ln_bounds(x: Fraction, terms: int = 40) -> tuple[Fraction, Fraction]:
    """Return rigorous rational lower/upper bounds for ln(x), x > 1.

    ln(x) = 2 * sum_{k=0}^{N-1} z^(2k+1)/(2k+1) + R_N,
    z = (x-1)/(x+1),
    0 < R_N < 2*z^(2N+1)/((2N+1)*(1-z^2)).
    """
    if x <= 1:
        raise ValueError("ln_bounds requires x > 1")
    z = (x - 1) / (x + 1)
    partial = 2 * sum(
        (z ** (2 * k + 1) / Fraction(2 * k + 1) for k in range(terms)),
        Fraction(0),
    )
    remainder_upper = (
        2 * z ** (2 * terms + 1)
        / (Fraction(2 * terms + 1) * (1 - z * z))
    )
    return partial, partial + remainder_upper


def binary_entropy_bounds(
    x: Fraction,
    logs: dict[Fraction, tuple[Fraction, Fraction]],
) -> tuple[Fraction, Fraction]:
    """Rigorous rational bounds for h(x), 0 < x < 1."""
    if not 0 < x < 1:
        raise ValueError("binary entropy argument must lie in (0,1)")
    a_lo, a_hi = logs[1 / x]
    b_lo, b_hi = logs[1 / (1 - x)]
    return (
        x * a_lo + (1 - x) * b_lo,
        x * a_hi + (1 - x) * b_hi,
    )


def decimal(q: Fraction) -> Decimal:
    return Decimal(q.numerator) / Decimal(q.denominator)


def main() -> None:
    arguments = (
        Fraction(10, 7),
        Fraction(10, 3),
        Fraction(5, 3),
        Fraction(5, 2),
        Fraction(4),
        Fraction(4, 3),
        Fraction(2),
        Fraction(3, 2),
        Fraction(7, 3),
    )
    logs = {x: ln_bounds(x, terms=40) for x in arguments}

    h_07 = binary_entropy_bounds(Fraction(7, 10), logs)
    h_06 = binary_entropy_bounds(Fraction(3, 5), logs)
    h_025 = binary_entropy_bounds(Fraction(1, 4), logs)
    ln_2 = logs[Fraction(2)]

    delta = (ln_2[0] - h_06[1], ln_2[1] - h_06[0])
    h_025_plus_delta = (
        h_025[0] + delta[0],
        h_025[1] + delta[1],
    )

    # Certifies p(delta) > 7/10.
    assert h_07[0] > h_025_plus_delta[1]

    # Certifies that the small root r(T) exists for 0 <= T <= delta.
    assert 4 * delta[1] < ln_2[0]

    # Conservative exact bounds for the scalar comparison.
    kappa_lower = (
        1 / logs[Fraction(3, 2)][1]
        - 1 / logs[Fraction(7, 3)][0]
    )
    tail_coefficient_upper = Fraction(3, 5) / ln_2[0]

    assert kappa_lower > Fraction(128, 100)
    assert tail_coefficient_upper < Fraction(87, 100)
    assert kappa_lower - tail_coefficient_upper > Fraction(42, 100)

    print("PASS: h(7/10) > h(1/4) + delta")
    print("PASS: 4*delta < ln(2)")
    print("kappa lower bound:", decimal(kappa_lower))
    print("tail coefficient upper bound:", decimal(tail_coefficient_upper))
    print("scalar margin lower bound:", decimal(kappa_lower - tail_coefficient_upper))
    print("ALL EXACT-RATIONAL ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
