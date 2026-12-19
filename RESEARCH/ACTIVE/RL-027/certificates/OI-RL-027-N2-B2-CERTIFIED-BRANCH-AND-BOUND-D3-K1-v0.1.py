#!/usr/bin/env python3
"""OMEGA-ISOP RL-027 N2-B.2 certified branch-and-bound, d=3,kappa=1.

Uses exact rational interval arithmetic from the adjacent verified N2-C.1 v0.3
core. The residual envelope F_2 is enclosed by a certified monotone root grid
and the analytic lower bound F_m(s) >= max(1/m, 1-s).
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction
from functools import lru_cache
from heapq import heappush, heappop
from pathlib import Path

F = Fraction
CORE_BLOB_SHA = "dfe468027100844ce220c2d7ad406fc6b026c3f8"


def load_core(path: Path):
    spec = importlib.util.spec_from_file_location("omega_n2c1_v03", str(path))
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def fstr(core, q: F) -> str:
    return core._fraction_to_string(q)


def floor_dec(core, q: F, places: int = 48) -> str:
    return core._decimal_bound(q, places, False)


def ceil_dec(core, q: F, places: int = 48) -> str:
    return core._decimal_bound(q, places, True)


@lru_cache(maxsize=50000)
def isolate_phi_root(core, m: int, target: F, width: F, base_terms: int):
    """Monotone certified root isolation for phi_m(u)=target, m>=2."""
    if not isinstance(m, int) or isinstance(m, bool) or m < 2:
        raise ValueError("m must be an integer >=2")
    if target <= 0 or width <= 0:
        raise ValueError("target and width must be positive")

    domain_terms = base_terms
    while True:
        lm = core.ln_point(F(m), domain_terms, {})
        if target < lm.lo:
            break
        if target > lm.hi:
            raise ValueError("target must be strictly below ln(m)")
        domain_terms *= 2

    def phi(u, terms, cache):
        return core.h_point(u, terms, cache) + (1-u)*core.ln_point(F(m-1), terms, cache)

    intervals = [(F(1, m), F(1))]
    level = 0
    while True:
        terms = base_terms + level
        cache = {}
        kept = []
        for a, b in intervals:
            fa = phi(a, terms, cache)
            fb = phi(b, terms, cache)
            if fb.lo > target or fa.hi < target:
                continue
            kept.append((a, b))
        if not kept:
            raise ArithmeticError("root isolator discarded every interval")
        lo = min(a for a, _ in kept)
        hi = max(b for _, b in kept)
        if hi-lo <= width and lo > F(1, m) and hi < 1:
            return core.Interval(lo, hi), terms, level+1
        next_intervals = []
        for a, b in kept:
            mid = (a+b)/2
            next_intervals.append((a, mid))
            next_intervals.append((mid, b))
        intervals = next_intervals
        level += 1


def Pm(m: int, u: F) -> F:
    return u*u + (1-u)*(1-u)/F(m-1)


def build_F_upper_grid(core, m: int, ln_m: core.Interval, step: F,
                       root_width: F, base_terms: int):
    """For each grid q, store an outward upper bound P_m(u_m(q).hi)."""
    qmax = ln_m.lo-F(1, 10**4)
    jmax = int(qmax//step)
    grid = {}
    evidence = []
    for j in range(jmax+1):
        q = j*step
        if q == 0:
            grid[q] = F(1)
            evidence.append({
                "q": fstr(core,q), "u_lo": "1", "u_hi": "1",
                "F_upper": "1", "terms": 0, "levels": 0
            })
            continue
        root, terms, levels = isolate_phi_root(core,m,q,root_width,base_terms)
        f_upper = Pm(m,root.hi)
        grid[q] = f_upper
        evidence.append({
            "q": fstr(core,q),
            "u_lo": fstr(core,root.lo),
            "u_hi": fstr(core,root.hi),
            "F_upper": fstr(core,f_upper),
            "terms": terms,
            "levels": levels
        })
    return grid, evidence, step


def F_interval_from_grid(m: int, qlo: F, qhi: F, grid: dict, step: F):
    """Certified enclosure for F_m(v), qlo<=v<=qhi.

    Lower bound: F_m(v)>=max(1/m,1-v)>=max(1/m,1-qhi).
    Upper bound: choose q_grid<=qlo. Since F_m is decreasing,
    F_m(v)<=F_m(q_grid)<=the certified grid upper bound.
    """
    if qhi < qlo:
        raise ValueError("empty entropy interval")
    f_lower = max(F(1,m), F(1)-qhi)
    j = int(max(F(0),qlo)//step)
    q_grid = min(j*step,max(grid))
    f_upper = grid[q_grid]
    return core_interval_placeholder(f_lower,f_upper),q_grid


def core_interval_placeholder(lo,hi):
    # Replaced at call sites by the loaded core's Interval class.
    return (lo,hi)


def Pd(d: int, x: F) -> F:
    return x*x + (1-x)*(1-x)/F(d-1)


def round_interval(core, iv, places=48):
    return core.Interval(F(floor_dec(core,iv.lo,places)),
                         F(ceil_dec(core,iv.hi,places)))


def certify_upper_point(core,d,roots,vals,xq,tq,root_width,base_terms):
    n=d-1
    if not (roots["xmin"].hi < xq < roots["x0"].lo):
        raise AssertionError("xq not strictly inside [xmin,x0]")
    if not tq>F(1,d):
        raise AssertionError("tq not above 1/d")
    if not xq-tq-vals["r0"].hi>0:
        raise AssertionError("tq<xq-r0 not strictly certified")
    fx=core.f_point(d,xq,base_terms,{})
    ht=core.h_point(tq,base_terms,{})
    if not ht.hi<fx.lo:
        raise AssertionError("h(tq)<f_d(xq) not strictly certified")
    v=(fx-ht)/(1-tq)
    ln_n=core.ln_point(F(n),base_terms,{})
    if v.lo<=0 or v.hi>=ln_n.lo:
        raise AssertionError("v is not certified inside (0,ln(n))")
    root,_,_=isolate_phi_root(core,n,v.hi,root_width,base_terms)
    F_lower=Pm(n,root.lo)
    upper=Pd(d,xq)-tq*tq-(1-tq)**2*F_lower
    return {"x":xq,"t":tq,"f_x":fx,"h_t":ht,"v":v,
            "F_lower":F_lower,"root":root,"U":upper}


def classify_box(core,d,box,r0_lower,U,log_terms,ln_n,grid,step):
    xa,xb,ta,tb=box
    fI=core.f_interval(d,core.Interval(xa,xb),log_terms,{})
    hI=core.h_interval(core.Interval(ta,tb),log_terms,{})
    C1_lower=ta-xb+r0_lower
    if C1_lower>0:
        return {"status":"PRUNED_C1","proof":{"C1_lower":C1_lower}}
    C2_lower=hI.lo-fI.hi
    if C2_lower>0:
        return {"status":"PRUNED_C2","proof":{"C2_lower":C2_lower}}
    den=core.Interval(1-tb,1-ta)
    if den.lo<=0:
        raise ArithmeticError("1-t denominator is not certified positive")
    vI=(fI-hI)/den
    if vI.hi<0:
        return {"status":"PRUNED_V","proof":{"v_upper":vI.hi}}
    if vI.lo>ln_n.hi:
        return {"status":"PRUNED_V","proof":{"v_lower":vI.lo,"ln_n_upper":ln_n.hi}}
    qlo=max(F(0),vI.lo)
    qhi=min(vI.hi,ln_n.hi)
    if qhi<qlo:
        return {"status":"PRUNED_V","proof":{"qlo":qlo,"qhi":qhi}}

    flow=max(F(1,d-1),F(1)-qhi)
    j=int(qlo//step)
    qgrid=min(j*step,max(grid))
    fupper=grid[qgrid]
    FI=core.Interval(flow,fupper)
    PI=core.Interval(Pd(d,xa),Pd(d,xb))
    t2=core.Interval(ta*ta,tb*tb)
    omt2=core.Interval((1-tb)**2,(1-ta)**2)
    GI=PI-t2-omt2*FI
    lower=GI.lo
    proof={"C1_lower":C1_lower,"C2_lower":C2_lower,
           "v":vI,"qlo":qlo,"qhi":qhi,"qgrid":qgrid,
           "F_interval":FI,"G_interval":GI}
    if lower>=U:
        return {"status":"PRUNED_UPPER","lower":lower,"proof":proof}
    return {"status":"RETAINED","lower":lower,"proof":proof}


def run(core_path:Path,tolerance:F,max_processed:int,log_terms:int,
        root_width:F,grid_step:F):
    core=load_core(core_path)
    d=3;kappa=F(1);n=d-1
    roots=core.isolate_roots_and_tuple(d,kappa,F(1,10**15))
    vals=core.evaluate_joint_tuple(roots)

    # Outward rational outer rectangle. Decimal endpoints are exact rationals.
    xmin_lo=F(core._decimal_bound(roots["xmin"].lo,24,False))
    x0_hi=F(core._decimal_bound(roots["x0"].hi,24,True))
    r0_lo=F(core._decimal_bound(vals["r0"].lo,24,False))
    outer=(xmin_lo,x0_hi,F(1,d),x0_hi-r0_lo)

    # Strict rational feasible point, certified against the exact constant intervals.
    xq=F(71241984,10**8)
    tq=F(70867660,10**8)
    up=certify_upper_point(core,d,roots,vals,xq,tq,F(1,10**13),24)
    U=up["U"]

    ln_n=core.ln_point(F(n),log_terms,{})
    grid,grid_evidence,step=build_F_upper_grid(core,n,ln_n,grid_step,root_width,log_terms)

    heap=[]
    records=[]
    counts={"processed":0,"pruned_C1":0,"pruned_C2":0,"pruned_V":0,
            "pruned_upper":0,"retained":0}
    next_id=0
    xspan=outer[1]-outer[0]
    tspan=outer[3]-outer[2]

    def add_box(box,parent_id,depth):
        nonlocal next_id
        result=classify_box(core,d,box,r0_lo,U,log_terms,ln_n,grid,step)
        rec={"id":next_id,"parent_id":parent_id,"depth":depth,
             "box":[fstr(core,q) for q in box],"status":result["status"],
             "lower_floor_48":floor_dec(core,result["lower"],48) if "lower" in result else None,
             "proof":{},"children":[]}
        if result["status"]=="PRUNED_C1":
            rec["proof"]["C1_lower_floor_48"]=floor_dec(core,result["proof"]["C1_lower"],48)
            counts["pruned_C1"]+=1
        elif result["status"]=="PRUNED_C2":
            rec["proof"]["C2_lower_floor_48"]=floor_dec(core,result["proof"]["C2_lower"],48)
            counts["pruned_C2"]+=1
        elif result["status"]=="PRUNED_V":
            for key,value in result["proof"].items():
                rec["proof"][key]=fstr(core,value)
            counts["pruned_V"]+=1
        elif result["status"]=="PRUNED_UPPER":
            counts["pruned_upper"]+=1
        else:
            counts["retained"]+=1
            pr=result["proof"]
            rec["proof"]={
                "C1_lower_floor_48":floor_dec(core,pr["C1_lower"],48),
                "C2_lower_floor_48":floor_dec(core,pr["C2_lower"],48),
                "v_lo_floor_48":floor_dec(core,pr["v"].lo,48),
                "v_hi_ceil_48":ceil_dec(core,pr["v"].hi,48),
                "qlo_floor_48":floor_dec(core,pr["qlo"],48),
                "qhi_ceil_48":ceil_dec(core,pr["qhi"],48),
                "qgrid":fstr(core,pr["qgrid"]),
                "F_lo_floor_48":floor_dec(core,pr["F_interval"].lo,48),
                "F_hi_ceil_48":ceil_dec(core,pr["F_interval"].hi,48)
            }
            heappush(heap,(result["lower"],next_id,box,depth))
        bid=next_id
        next_id+=1
        records.append(rec)
        return bid

    add_box(outer,None,0)
    while heap and counts["processed"]<max_processed:
        gl,bid,box,depth=heappop(heap)
        if U-gl<=tolerance:
            heappush(heap,(gl,bid,box,depth))
            break
        xa,xb,ta,tb=box
        nx=(xb-xa)/xspan
        nt=(tb-ta)/tspan
        if nx>nt:
            mid=(xa+xb)/2
            children=[(xa,mid,ta,tb),(mid,xb,ta,tb)]
            split="x"
        else:
            mid=(ta+tb)/2
            children=[(xa,xb,ta,mid),(xa,xb,mid,tb)]
            split="t"
        records[bid]["status"]="SPLIT"
        records[bid]["split"]=split
        records[bid]["mid"]=fstr(core,mid)
        records[bid]["children"]=[
            add_box(child,bid,depth+1) for child in children
        ]
        counts["processed"]+=1

    lower_exact=heap[0][0] if heap else U
    L_cert=F(core._decimal_bound(lower_exact,24,False))
    gap=U-L_cert
    frontier=[entry[1] for entry in heap]
    frontier_status=sorted(rec["id"] for rec in records if rec["status"]=="RETAINED")
    if sorted(frontier)!=frontier_status:
        raise AssertionError("frontier does not match retained partition")
    status="CERTIFIED" if L_cert>0 and gap<=tolerance else "INCOMPLETE"

    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    output={
        "status":status,
        "source":{"core_blob_sha":CORE_BLOB_SHA,"script_sha256":script_sha256},
        "input":{"d":d,"kappa":fstr(core,kappa)},
        "tolerance":fstr(core,tolerance),
        "algorithm":{
            "log_terms":log_terms,
            "F_root_width":fstr(core,root_width),
            "F_grid_step":fstr(core,grid_step),
            "F_grid_count":len(grid_evidence),
            "F_grid":grid_evidence,
            "outer_box":[fstr(core,q) for q in outer]
        },
        "constants":{
            "x_min":[core._decimal_bound(roots["xmin"].lo,24,False),
                     core._decimal_bound(roots["xmin"].hi,24,True)],
            "x0":[core._decimal_bound(roots["x0"].lo,24,False),
                  core._decimal_bound(roots["x0"].hi,24,True)],
            "r0":[core._decimal_bound(vals["r0"].lo,24,False),
                  core._decimal_bound(vals["r0"].hi,24,True)],
            "proof_tuple":{key:fstr(core,value) for key,value in vals["proof_tuple"].items()}
        },
        "upper_point":{
            "x":fstr(core,xq),"t":fstr(core,tq),
            "f_x":[core._decimal_bound(up["f_x"].lo,24,False),core._decimal_bound(up["f_x"].hi,24,True)],
            "h_t":[core._decimal_bound(up["h_t"].lo,24,False),core._decimal_bound(up["h_t"].hi,24,True)],
            "v":[core._decimal_bound(up["v"].lo,24,False),core._decimal_bound(up["v"].hi,24,True)],
            "F_lower":fstr(core,up["F_lower"]),
            "U_cert":fstr(core,U)
        },
        "certificate":{
            "L_cert":fstr(core,L_cert),"U_cert":fstr(core,U),"gap":fstr(core,gap),
            "frontier_count":len(frontier),"frontier_ids":frontier,
            "processed_splits":counts["processed"],"record_count":len(records),
            "counts":counts
        },
        "records":records
    }
    return output


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--core",default=None)
    parser.add_argument("--tolerance",default="1/1000")
    parser.add_argument("--max-processed",type=int,default=2000)
    parser.add_argument("--log-terms",type=int,default=8)
    parser.add_argument("--root-width",default="1/10000")
    parser.add_argument("--grid-step",default="1/200")
    parser.add_argument("--output",default="OI-RL-027-N2-C1-EPSILON-FAR-D3-K1-CERTIFICATE-v0.1.json")
    args=parser.parse_args()
    here=Path(__file__).resolve().parent
    core_path=Path(args.core) if args.core else here/"OI-RL-027-N2-C1-RATIONAL-INTERVAL-CORE-v0.3.py"
    result=run(core_path,F(args.tolerance),args.max_processed,args.log_terms,
               F(args.root_width),F(args.grid_step))
    Path(args.output).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k!="records"},ensure_ascii=False,indent=2))
    print("records_sha256",hashlib.sha256(
        json.dumps(result["records"],ensure_ascii=False,separators=(",",":")).encode("utf-8")
    ).hexdigest())


if __name__=="__main__":
    main()
