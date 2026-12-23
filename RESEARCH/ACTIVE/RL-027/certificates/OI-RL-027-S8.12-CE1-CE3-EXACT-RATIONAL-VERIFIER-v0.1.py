#!/usr/bin/env python3
"""Exact-rational exhaustive verifier for RL-027 S8.12 CE1-CE3."""
from fractions import Fraction as F
from itertools import combinations, permutations
CELLS=tuple((i,j) for i in range(2) for j in range(4))
PAIRINGS=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
CASES={
"CE1":((F(3,5),F(2,5)),(F(1,2),F(7,25),F(11,50),F(0)),
       (F(1,2),F(11,50),F(9,50),F(1,10)),F(58,125),F(58,125),F(14,25),F(12,125),F(1,50)),
"CE2":((F(3,4),F(1,4)),(F(1,2),F(1,2),F(0),F(0)),
       (F(3,8),F(3,8),F(1,8),F(1,8)),F(0),F(0),F(1),F(1),F(0)),
"CE3":((F(3,5),F(2,5)),(F(13,25),F(6,25),F(6,25),F(0)),
       (F(13,25),F(6,25),F(4,25),F(2,25)),F(64,125),F(64,125),F(64,125),F(0),F(6,125))}
def compatible(pairing):
    group={c:g for g,cols in enumerate(pairing) for c in cols}
    return [T for T in combinations(CELLS,4)
            if len({(i,group[j]) for i,j in T})==4]
def l1(x,y): return sum((abs(a-b) for a,b in zip(x,y)),F(0))
def verify(name,data):
    p,t,b,eDM,eC,eCC,eK,eG=data
    assert sum(p)==sum(t)==sum(b)==1
    P=[p[i]*t[j] for i,j in CELLS]
    DM=l1(sorted(P,reverse=True),sorted(list(b)+[F(0)]*4,reverse=True))
    costs=[]; union=set()
    for pairing in PAIRINGS:
        sets=compatible(pairing); union.update(tuple(sorted(T)) for T in sets)
        best=None
        for T in sets:
            ix=[i*4+j for i,j in T]
            rest=sum((P[k] for k in range(8) if k not in ix),F(0))
            for assignment in permutations(b):
                c=rest+sum((abs(assignment[z]-P[k]) for z,k in enumerate(ix)),F(0))
                best=c if best is None or c<best else best
        costs.append(best)
    C=min(costs); kap=C-DM
    top=max(sum((P[i*4+j] for i,j in S),F(0)) for S in combinations(CELLS,4))
    comp=max(sum((P[i*4+j] for i,j in T),F(0))
             for g in PAIRINGS for T in compatible(g))
    Gamma=top-comp
    assert len(union)==36 and [len(compatible(g)) for g in PAIRINGS]==[16,16,16]
    assert (DM,C,costs[0],costs[0]-DM,Gamma)==(eDM,eC,eCC,eK,eG),(name,DM,C,costs,Gamma)
    assert 0<=kap<=2*Gamma
    return DM,C,kap,costs,Gamma,top,comp
def main():
    print("Exact Fraction verifier; no floating-point arithmetic.")
    for name,data in CASES.items():
        dm,c,kap,costs,g,top,comp=verify(name,data)
        print(f"{name}: D_M={dm}; C_grp={c}; kappa_grp={kap}; C_g={costs}; Gamma_grp={g}; top={top}; compatible={comp}")
    print("PASS: all exact-rational assertions succeeded.")
if __name__=="__main__": main()
