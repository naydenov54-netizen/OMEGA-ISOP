#!/usr/bin/env python3
"""Exact-rational scalar verifier for the low-kappa L(x)*x_kappa bound."""
from fractions import Fraction as Q

N = 120

def ln_m(m, terms=N):
    m = Q(m)
    assert Q(1) <= m <= Q(2)
    z = (m-1)/(m+1)
    z2 = z*z
    term, partial = z, Q(0)
    for j in range(terms):
        partial += term/Q(2*j+1)
        term *= z2
    remainder = 2*term/Q(2*terms+1)/(1-z2) if z else Q(0)
    return (2*partial, 2*partial+remainder)

def lnq(q, terms=N):
    q = Q(q)
    if q <= 0:
        raise ValueError("logarithm argument must be positive")
    if q == 1:
        return (Q(0), Q(0))
    k = q.numerator.bit_length()-q.denominator.bit_length()
    while q < Q(2)**k:
        k -= 1
    while q >= Q(2)**(k+1):
        k += 1
    a = ln_m(Q(2), terms)
    b = ln_m(q/Q(2)**k, terms)
    if k >= 0:
        return (k*a[0]+b[0], k*a[1]+b[1])
    return (k*a[1]+b[0], k*a[0]+b[1])

def main():
    # Scalar logarithmic inequalities used in the two u-regimes.
    assert lnq(Q(50, 3))[1] < 3
    assert lnq(Q(100, 3))[1] < 4
    assert lnq(Q(20000, 8107))[1] < 1

    # Weighted first term: (1-u)*L(x)/(4*Lm) < 175/338 < 13/25.
    term1_upper = Q(7, 2)/(4*Q(169, 100))
    assert term1_upper == Q(175, 338)
    assert term1_upper < Q(13, 25)

    # Second term: split u<=1/2 and u>=1/2.
    term2_small_u_upper = Q(1, 2)*4/(2*Q(5, 2))
    term2_large_u_upper = Q(1, 2)*(1+1/Q(5, 2))
    assert term2_small_u_upper == Q(2, 5)
    assert term2_large_u_upper == Q(7, 10)

    assert term1_upper+term2_small_u_upper < Q(23, 25)
    assert term1_upper+term2_large_u_upper < Q(61, 50)

    # Combine with the I.51 bound |h'(t)*t_kappa|<41/20.
    full_g_kappa_upper = Q(41, 20)+Q(61, 50)
    assert full_g_kappa_upper == Q(327, 100)

    print("PASS: exact Fraction scalar verifier")
    print("scope: d=4, 0<kappa<=0.98, 0<=u<=1")
    print("first weighted term upper:", term1_upper)
    print("small-u L(x)*x_kappa upper:",
          term1_upper+term2_small_u_upper)
    print("large-u L(x)*x_kappa upper:",
          term1_upper+term2_large_u_upper)
    print("combined |partial_kappa g| upper:",
          full_g_kappa_upper)
    print("all assertions passed")

if __name__ == "__main__":
    main()
