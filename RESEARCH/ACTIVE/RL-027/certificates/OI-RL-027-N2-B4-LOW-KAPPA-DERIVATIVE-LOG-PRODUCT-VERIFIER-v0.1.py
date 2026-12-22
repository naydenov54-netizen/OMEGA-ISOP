#!/usr/bin/env python3
"""Exact-rational scalar verifier for the low-kappa h'(t)*t_kappa bound."""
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

def hq(x):
    x = Q(x)
    if x in (0, 1):
        return (Q(0), Q(0))
    a, b = lnq(x), lnq(1-x)
    return (-x*a[1]-(1-x)*b[1],
            -x*a[0]-(1-x)*b[0])

def f4q(x):
    x = Q(x)
    h = hq(x)
    l3 = lnq(3)
    return (h[0]+(1-x)*l3[0],
            h[1]+(1-x)*l3[1])

def main():
    ln2 = lnq(2)
    assert f4q(Q(8107, 10000))[0] > ln2[1]
    assert f4q(Q(645, 1000))[0] > Q(245, 1000)+ln2[1]
    assert f4q(Q(82, 100))[1] < ln2[0]
    assert lnq(Q(243, 19))[0] > Q(5, 2)
    assert lnq(Q(387, 71))[0] > Q(169, 100)

    # rho(R) is increasing; xmin<0.82 gives rho0<rho(0.82)<13/20.
    R82 = Q(3)*Q(82, 100)/(1-Q(82, 100))
    L82 = lnq(R82)
    rho82_upper = (R82-1-L82[0])/(6*L82[0])
    assert rho82_upper < Q(13, 20)

    # Elementary logarithmic constants for the two s-regimes.
    assert lnq(Q(100, 3))[1] < 4
    assert lnq(6)[1] < 2
    assert lnq(12)[1] < Q(5, 2)
    assert lnq(Q(200, 3))[1] < 5
    assert lnq(8)[1] < 3

    # |rho_kappa| < 1/[8*L_m^2*(1-xmin)^2] < 7/5.
    rho_prime_upper = 1/(8*Q(169, 100)**2*Q(9, 50)**2)
    assert rho_prime_upper < Q(7, 5)

    # E_kappa formula gives |E'|<95/1000.
    rho = Q(13, 20)
    b = Q(19, 100)
    L0 = Q(5, 2)
    x0 = Q(8107, 10000)
    Eprime_upper = (rho*Q(7, 5)*b/L0
                    + rho**2/(4*L0**2)
                    + rho**2/(4*x0*L0**3))
    assert Eprime_upper < Q(95, 1000)

    # For s>=1/2, the weighted x_kappa*D and E'*D estimates.
    xkappa_D_upper = Q(2, 3)+Q(9, 10)
    Eprime_D_upper = (Q(91, 100)*Q(38, 100)
                      + Q(169, 400)/4*Q(4, 5)
                      + Q(14, 100)*Q(8, 25))
    assert xkappa_D_upper == Q(47, 30)
    assert Eprime_D_upper == Q(4751, 10000)
    assert Eprime_D_upper < Q(48, 100)
    assert xkappa_D_upper+Eprime_D_upper < Q(41, 20)

    # For s<=1/2: |h'|<3 and |t_kappa|<(.2+.095)/2.
    small_s_product_upper = Q(3, 2)*(Q(1, 5)+Q(95, 1000))
    assert small_s_product_upper == Q(177, 400)
    assert small_s_product_upper < Q(9, 20)

    print("PASS: exact Fraction scalar verifier")
    print("scope: d=4, 0<kappa<=0.98, 0<=u,s<=1")
    print("rho_kappa upper:", rho_prime_upper)
    print("E_kappa upper:", Eprime_upper)
    print("x_kappa*D upper:", xkappa_D_upper)
    print("E_kappa*D upper:", Eprime_D_upper)
    print("large-s |h'(t)*t_kappa| upper:",
          xkappa_D_upper+Eprime_D_upper)
    print("small-s product upper:", small_s_product_upper)
    print("all assertions passed")

if __name__ == "__main__":
    main()
