#!/usr/bin/env python3
"""Exact-rational scalar verifier for the N2-B.4 low-kappa projection lemma."""
from fractions import Fraction as Q

N = 120

def ln_unit(m, terms=N):
    """Enclose ln(m) for rational 1 <= m <= 2 by an atanh series."""
    m = Q(m)
    assert Q(1) <= m <= Q(2)
    z = (m - 1) / (m + 1)
    z2 = z * z
    term = z
    partial = Q(0)
    for j in range(terms):
        partial += term / Q(2*j + 1)
        term *= z2
    remainder = 2 * term / (Q(2*terms + 1) * (1-z2)) if z else Q(0)
    return 2*partial, 2*partial + remainder

def lnq(q, terms=N):
    """Enclose ln(q), q>0, with correct endpoint reversal for negative k."""
    q = Q(q)
    if q <= 0:
        raise ValueError("logarithm argument must be positive")
    if q == 1:
        return Q(0), Q(0)
    k = q.numerator.bit_length() - q.denominator.bit_length()
    while q < Q(2)**k:
        k -= 1
    while q >= Q(2)**(k+1):
        k += 1
    a = ln_unit(Q(2), terms)
    b = ln_unit(q / Q(2)**k, terms)
    if k >= 0:
        return k*a[0] + b[0], k*a[1] + b[1]
    return k*a[1] + b[0], k*a[0] + b[1]

def h_interval(x):
    x = Q(x)
    if x in (0, 1):
        return Q(0), Q(0)
    lx = lnq(x)
    ly = lnq(1-x)
    return (-x*lx[1]-(1-x)*ly[1],
            -x*lx[0]-(1-x)*ly[0])

def f4_interval(x):
    x = Q(x)
    hx = h_interval(x)
    l3 = lnq(3)
    return hx[0] + (1-x)*l3[0], hx[1] + (1-x)*l3[1]

def main():
    ln2 = lnq(2)
    ln3 = lnq(3)

    # Delta slab A: 0 < kappa <= 1/2.
    assert f4_interval(Q(95,100))[0] > Q(1,4)
    assert f4_interval(Q(82,100))[1] < ln2[0]

    # Delta slab B: 1/2 <= kappa <= 0.98.
    assert f4_interval(Q(88,100))[0] > Q(49,100)
    assert f4_interval(Q(76,100))[1] < ln2[0] + Q(1,8)

    # Integer projection constant: 25/(3 ln(3)) < 8.
    assert 24*ln3[0] > 25

    # Exact rational separation margins used in the two slabs.
    assert Q(95,100) - Q(82,100) == Q(13,100)
    assert Q(13,100) > Q(3,25)
    assert Q(88,100) - Q(76,100) == Q(3,25)

    print("PASS: N2-B.4 low-kappa projection scalar certificate")
    print("method: exact Fraction arithmetic; 120-term atanh series")
    print("all five logarithmic/entropy enclosures and rational margins passed")

if __name__ == "__main__":
    main()
