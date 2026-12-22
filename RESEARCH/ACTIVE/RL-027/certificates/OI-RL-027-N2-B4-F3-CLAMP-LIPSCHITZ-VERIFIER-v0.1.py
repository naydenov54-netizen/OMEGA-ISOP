#!/usr/bin/env python3
"""Exact rational scalar checks for the N2-B.4 F3 clamp/Lipschitz lemma."""
from fractions import Fraction as Q

N=120

def ln_m(m,terms=N):
    z=(m-1)/(m+1); z2=z*z; term=z; p=Q(0)
    for j in range(terms):
        p += term/Q(2*j+1)
        term *= z2
    rem=2*term/Q(2*terms+1)/(1-z2) if z else Q(0)
    return 2*p,2*p+rem

def lnq(q,terms=N):
    q=Q(q)
    if q<=0: raise ValueError("positive argument required")
    if q==1:return Q(0),Q(0)
    k=q.numerator.bit_length()-q.denominator.bit_length()
    while q<Q(2)**k:k-=1
    while q>=Q(2)**(k+1):k+=1
    a=ln_m(Q(2),terms); b=ln_m(q/Q(2)**k,terms)
    z=(k*a[0]+b[0],k*a[1]+b[1])
    return min(z),max(z)

def main():
    l22_3=lnq(Q(22,3))
    l1323_59=lnq(Q(1323,59))
    l4=lnq(Q(4))
    assert l22_3[1]<2
    assert l1323_59[1]<Q(10,3)
    assert l4[1]<Q(7,5)

    # Rational derivative-envelope and objective bounds.
    F3prime_abs=Q(3,4)
    one_minus_t=Q(3,4)
    f4prime_abs=Q(10,3)
    T=one_minus_t*F3prime_abs*f4prime_abs
    assert T==Q(15,8)
    P4prime_lo=Q(1192,1000)
    P4prime_hi=Q(632,375)
    Gx_lo=P4prime_lo-T
    Gx_hi=P4prime_hi
    assert Gx_lo==Q(-683,1000)
    assert max(abs(Gx_lo),abs(Gx_hi))<Q(1686,1000)

    Gt_base_abs=Q(168,100)
    F3prime_ln4=F3prime_abs*Q(7,5)
    Gt_bound=Gt_base_abs+F3prime_ln4
    assert Gt_bound==Q(273,100)
    assert Gt_bound<Q(2736,1000)

    Gk=Q(1686,1000)*Q(163,1000)+Q(2736,1000)*Q(165,1000)
    Gu=Q(182,1000)*(Q(1686,1000)+Q(2736,1000))
    Gs=Q(63,100)*Q(2736,1000)
    Lz=Gu+Gs
    gk=2*Q(165,1000)+Q(10,3)*Q(163,1000)
    H=Q(20,9)*Q(874,1000)
    K=Q(727,1000)+Q(253,100)*H
    assert Gk==Q(363129,500000) and Gk<Q(727,1000)
    assert Gu==Q(201201,250000) and Gu<Q(805,1000)
    assert Gs==Q(10773,6250) and Gs<Q(1724,1000)
    assert Lz==Q(632121,250000) and Lz<Q(253,100)
    assert gk==Q(131,150) and gk<Q(874,1000)
    assert H==Q(437,225) and H<Q(1943,1000)
    assert K==Q(253837,45000) and K<Q(113,20)

    print("PASS: exact rational logarithm comparisons with N=120 atanh terms")
    print("ln(22/3) upper =",float(l22_3[1]))
    print("ln(1323/59) upper =",float(l1323_59[1]))
    print("ln(4) upper =",float(l4[1]))
    print("T_max =",T,"; Gx in (",Gx_lo,",",Gx_hi,")")
    print("Gt_bound =",Gt_bound)
    print("Gk =",Gk,"< 727/1000")
    print("Gu =",Gu,"< 805/1000")
    print("Gs =",Gs,"< 1724/1000")
    print("Lip_z <=",Lz,"< 253/100")
    print("g_kappa <=",gk,"< 874/1000")
    print("Hausdorff coefficient <=",H,"< 1943/1000")
    print("value coefficient =",K,"< 113/20 = 5.65")

if __name__=="__main__":
    main()
