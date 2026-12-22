#!/usr/bin/env python3
"""Exact-rational scalar certificate for r0(kappa)=E on 0<kappa<=0.98."""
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
    f08107 = f4q(Q(8107, 10000))
    f0645 = f4q(Q(645, 1000))
    f082 = f4q(Q(82, 100))

    # Root monotonicity transfers these scalar signs to all 0<kappa<=0.98.
    assert f08107[0] > ln2[1]
    assert f0645[0] > Q(245, 1000)+ln2[1]
    assert f082[1] < ln2[0]

    # L(x0)>ln(243/19)>5/2 and L(xmin)>ln(387/71)>169/100.
    assert lnq(Q(243, 19))[0] > Q(5, 2)
    assert lnq(Q(387, 71))[0] > Q(169, 100)

    # rho(R)=(R-1-ln(R))/(6 ln(R)) is increasing for R>1.
    # Since xmin<0.82, rho0<rho(0.82)<13/20.
    R82 = Q(3)*Q(82, 100)/(1-Q(82, 100))
    L82 = lnq(R82)
    rho82_upper = (R82-1-L82[0])/(6*L82[0])
    assert rho82_upper < Q(13, 20)

    # A>(0.645-1/4)/2=79/400; E<(13/20)^2*(19/100)/5.
    A_lower = (Q(645, 1000)-Q(1, 4))/2
    E_upper = Q(13, 20)**2*Q(19, 100)/5
    assert A_lower == Q(79, 400)
    assert E_upper == Q(3211, 200000)
    assert A_lower > E_upper

    # C=2/3+2*rho0<2. The exact B/E identity yields this lower bound.
    B_over_E_lower = (Q(15, 46)
                      * (2*Q(9, 50)*Q(169, 100))
                      / (Q(13, 20)*Q(19, 100)))
    assert B_over_E_lower == Q(702, 437)
    assert B_over_E_lower > 1

    print("PASS: exact Fraction scalar certificate")
    print("scope: 0 < kappa <= 0.98")
    print("A lower bound:", A_lower)
    print("E upper bound:", E_upper)
    print("B/E lower bound:", B_over_E_lower)
    print("rho(0.82) upper:", rho82_upper)
    print("all assertions passed")

if __name__ == "__main__":
    main()
