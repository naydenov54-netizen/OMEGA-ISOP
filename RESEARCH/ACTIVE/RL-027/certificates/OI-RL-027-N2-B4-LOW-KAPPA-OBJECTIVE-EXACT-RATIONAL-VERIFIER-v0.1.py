#!/usr/bin/env python3
"""Exact-rational scalar verifier for low-kappa N2-B.4 objective Lipschitz bounds."""
from fractions import Fraction as Q

N = 120

def ln_unit(m, terms=N):
    m = Q(m)
    assert Q(1) <= m <= Q(2)
    z = (m-1)/(m+1)
    z2 = z*z
    term = z
    partial = Q(0)
    for j in range(terms):
        partial += term/Q(2*j+1)
        term *= z2
    remainder = 2*term/(Q(2*terms+1)*(1-z2)) if z else Q(0)
    return 2*partial, 2*partial+remainder

def lnq(q, terms=N):
    q = Q(q)
    if q <= 0:
        raise ValueError("logarithm argument must be positive")
    if q == 1:
        return Q(0), Q(0)
    k = q.numerator.bit_length()-q.denominator.bit_length()
    while q < Q(2)**k:
        k -= 1
    while q >= Q(2)**(k+1):
        k += 1
    a = ln_unit(Q(2), terms)
    b = ln_unit(q/Q(2)**k, terms)
    if k >= 0:
        return k*a[0]+b[0], k*a[1]+b[1]
    return k*a[1]+b[0], k*a[0]+b[1]

def h_interval(x):
    x = Q(x)
    a = lnq(x)
    b = lnq(1-x)
    return -x*a[1]-(1-x)*b[1], -x*a[0]-(1-x)*b[0]

def f4_interval(x):
    x = Q(x)
    h = h_interval(x)
    l3 = lnq(3)
    return h[0]+(1-x)*l3[0], h[1]+(1-x)*l3[1]

def main():
    # If x >= 19/20 and the point is feasible, then t > 1/2.
    assert f4_interval(Q(19,20))[1] < h_interval(Q(1,4))[0]

    # For q=1-x <= 1/20, q*ln(3/q) is increasing and
    # 2*q*ln(3/q) <= (1/10)*ln(60) < 1/2.
    l60 = lnq(60)
    assert l60[0] > 1
    assert l60[1] < 5

    print("PASS: N2-B.4 low-kappa objective scalar certificate")
    print("method: exact Fraction arithmetic; 120-term atanh series")
    print("f4(19/20)<h(1/4) and 1<ln(60)<5 certified")

if __name__ == "__main__":
    main()
