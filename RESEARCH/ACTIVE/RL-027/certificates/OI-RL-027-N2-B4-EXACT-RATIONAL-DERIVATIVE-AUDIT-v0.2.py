#!/usr/bin/env python3
"""Exact-rational interval audit for N2-B.4 d=4, kappa in [99/100,101/100]."""
from fractions import Fraction as Q

N = 120
STEPS = 100

def ln_m(m, terms=N):
    assert Q(1) <= m <= Q(2)
    z = (m-1)/(m+1)
    z2 = z*z
    term, partial = z, Q(0)
    for j in range(terms):
        partial += term/Q(2*j+1)
        term *= z2
    rem = 2*term/Q(2*terms+1)/(1-z2) if z else Q(0)
    return (2*partial, 2*partial+rem)

def lnq(q, terms=N):
    q = Q(q)
    if q <= 0:
        raise ValueError("ln requires positive rational")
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

def hq(x, terms=N):
    x = Q(x)
    if x in (0,1):
        return (Q(0),Q(0))
    a,b = lnq(x,terms),lnq(1-x,terms)
    return (-x*a[1]-(1-x)*b[1], -x*a[0]-(1-x)*b[0])

def f4q(x, terms=N):
    x=Q(x)
    a,b=hq(x,terms),lnq(3,terms)
    return (a[0]+(1-x)*b[0],a[1]+(1-x)*b[1])

class I:
    def __init__(self,a,b=None):
        self.lo=Q(a); self.hi=Q(a if b is None else b)
        if self.lo>self.hi: raise ValueError("reversed interval")
    def __add__(x,y):
        y=ii(y); return I(x.lo+y.lo,x.hi+y.hi)
    __radd__=__add__
    def __neg__(x): return I(-x.hi,-x.lo)
    def __sub__(x,y): return x+(-ii(y))
    def __rsub__(x,y): return ii(y)-x
    def __mul__(x,y):
        y=ii(y); z=(x.lo*y.lo,x.lo*y.hi,x.hi*y.lo,x.hi*y.hi)
        return I(min(z),max(z))
    __rmul__=__mul__
    def inv(x):
        if x.lo<=0<=x.hi: raise ZeroDivisionError("interval contains zero")
        return I(1/x.hi,1/x.lo)
    def __truediv__(x,y): return x*ii(y).inv()
    def __rtruediv__(x,y): return ii(y)*x.inv()

def ii(x): return x if isinstance(x,I) else I(x)
def iln(x):
    x=ii(x)
    if x.lo<=0: raise ValueError("ln interval not positive")
    return I(lnq(x.lo)[0],lnq(x.hi)[1])

def root_point(target):
    lo,hi=Q(1,4),Q(1)
    if not (f4q(lo)[0]>target and f4q(hi)[1]<target):
        raise ValueError("root target not bracketed")
    for _ in range(STEPS):
        mid=(lo+hi)/2
        fm=f4q(mid)
        if fm[0]>target: lo=mid
        elif fm[1]<target: hi=mid
        else: raise ArithmeticError("increase N: midpoint sign unresolved")
    return I(lo,hi)

def root_target_interval(target):
    # f4 is strictly decreasing: larger target gives smaller root.
    a=root_point(target.hi)
    b=root_point(target.lo)
    return I(a.lo,b.hi)

def out(q,places=12,up=False):
    scale=10**places; v=q*scale
    n=(-((-v.numerator)//v.denominator)) if up else v.numerator//v.denominator
    sign="-" if n<0 else ""
    n=abs(n)
    return sign+str(n//scale)+"."+str(n%scale).zfill(places)

def show(name,x):
    print(f"{name}=[{out(x.lo)},{out(x.hi,up=True)}]")

def main():
    ln2=I(*lnq(2))
    k_lo,k_hi=Q(99,100),Q(101,100)
    x0_lo=root_target_interval(I(k_lo/2))
    x0_hi=root_target_interval(I(k_hi/2))
    xm_lo=root_target_interval(I(k_lo/4)+ln2)
    xm_hi=root_target_interval(I(k_hi/4)+ln2)
    x0=I(x0_hi.lo,x0_lo.hi)
    xm=I(xm_hi.lo,xm_lo.hi)
    delta_at_lo=x0_lo-xm_lo
    delta_at_hi=x0_hi-xm_hi

    # Implicit derivatives: f4'(x)=ln((1-x)/(3x)).
    x0p=1/(2*iln((1-x0)/(3*x0)))
    xmp=1/(4*iln((1-xm)/(3*xm)))
    deltap=x0p-xmp
    assert deltap.hi < 0
    delta=I(delta_at_hi.lo,delta_at_lo.hi)

    Rm=3*xm/(1-xm)
    R0=3*x0/(1-x0)
    Lm=iln(Rm)
    L=iln(R0)
    Rmp=3*xmp/((1-xm)*(1-xm))
    Lmp=xmp/(xm*(1-xm))
    M=Rm-1-Lm
    Mp=(1-1/Rm)*Rmp
    rhop=(Mp*Lm-M*Lmp)/(6*Lm*Lm)

    # q(R)=(R-1-ln R)/ln R is increasing for R>1.
    def rho_at(R):
        LR=iln(R)
        return (R-1-LR)/(6*LR)
    rho=I(rho_at(Rm.lo).lo,rho_at(Rm.hi).hi)
    Lp=x0p/(x0*(1-x0))
    E=rho*rho*(1-x0)/(2*L)
    Ep=E*(2*rhop/rho-x0p/(1-x0)-Lp/L)

    # g(x)=(1-x)M(3x/(1-x))/3 is increasing:
    # 3*g'(x)=3-3/R+ln(R)>0 for R>1.
    def c0_at(x):
        R=3*x/(1-x); LR=iln(R); MR=R-1-LR
        return (1-x)*MR/3
    c0=I(c0_at(xm.lo).lo,c0_at(xm.hi).hi)
    A=(xm-Q(1,4))/2
    C=2*(1+3*rho)/3
    B=c0/(2*(Q(8,3)+C*L))

    f081=f4q(Q(81,100))
    h805=hq(Q(805,1000))
    l243=lnq(Q(243,19))
    assert f081[0] > ln2.hi
    assert h805[1] < Q(495,1000)
    assert l243[0] > Q(5,2)
    assert A.lo > E.hi and B.lo > E.hi
    assert Q(18,100) < delta.lo and delta.hi < Q(182,1000)
    assert Q(697,1000) < xm.lo and x0.hi < Q(882,1000)
    assert Q(2,1000) < E.lo and E.hi < Q(3,1000)
    assert abs(x0p.lo) < Q(163,1000) and abs(xmp.lo) < Q(130,1000)
    assert (max(abs(x0p.lo),abs(xmp.lo))+max(abs(Ep.lo),abs(Ep.hi))) < Q(165,1000)
    assert Ep.lo > Q(1094,10**6) and Ep.hi < Q(1948,10**6)
    assert x0.hi-E.lo < Q(88,100)

    print("N=120 atanh terms; root bisection steps=100; all endpoints exact Fractions")
    for name,val in [("xmin",xm),("x0",x0),("xmin_prime",xmp),("x0_prime",x0p),
                     ("delta",delta),("delta_prime",deltap),("rho",rho),
                     ("rho_prime",rhop),("A",A),("B",B),("E",E),("E_prime",Ep)]:
        show(name,val)
    print("A-E lower gap =",out(A.lo-E.hi,15))
    print("B-E lower gap =",out(B.lo-E.hi,15))
    print("f4(0.81) =",out(f081[0],15),out(f081[1],15,True))
    print("ln(2) =",out(ln2.lo,15),out(ln2.hi,15,True))
    print("h(0.805) =",out(h805[0],15),out(h805[1],15,True))
    print("ln(243/19) =",out(l243[0],15),out(l243[1],15,True))
    print("PASS: A>E, B>E, r0=E throughout interval; derivative enclosures fit audit claims.")

if __name__=="__main__":
    main()
