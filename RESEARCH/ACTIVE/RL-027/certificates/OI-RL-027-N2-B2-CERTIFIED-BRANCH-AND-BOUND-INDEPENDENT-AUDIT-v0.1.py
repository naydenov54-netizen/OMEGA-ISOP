#!/usr/bin/env python3
"""Independent verifier for the N2-B.2 d=3,kappa=1 certificate."""
import json, hashlib, importlib.util, sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter

ROOT=Path(__file__).resolve().parent
CERT=ROOT/"OI-RL-027-N2-C1-EPSILON-FAR-D3-K1-CERTIFICATE-v0.1.json"
CORE=ROOT/"OI-RL-027-N2-C1-RATIONAL-INTERVAL-CORE-v0.3.py"

spec=importlib.util.spec_from_file_location("core_audit",str(CORE))
core=importlib.util.module_from_spec(spec);sys.modules[spec.name]=core;spec.loader.exec_module(core)
D=json.loads(CERT.read_text())
assert D["status"]=="CERTIFIED"
assert D["source"]["core_blob_sha"]=="dfe468027100844ce220c2d7ad406fc6b026c3f8"
BBSOURCE=ROOT/"OI-RL-027-N2-B2-CERTIFIED-BRANCH-AND-BOUND-D3-K1-v0.1.py"
assert hashlib.sha256(BBSOURCE.read_bytes()).hexdigest()==D["source"]["script_sha256"]
assert hashlib.sha1(f"blob {BBSOURCE.stat().st_size}\0".encode()+BBSOURCE.read_bytes()).hexdigest()=="e00f0b356312075f0ad0533d5961db811344fd30"
d=3;n=2;terms=D["algorithm"]["log_terms"]
width=F(D["algorithm"]["F_root_width"])
step=F(D["algorithm"]["F_grid_step"])
tol=F(D["tolerance"])
U=F(D["certificate"]["U_cert"])
L=F(D["certificate"]["L_cert"])

def Pm(m,u): return u*u+(1-u)*(1-u)/F(m-1)
def Pd(d,x): return x*x+(1-x)*(1-x)/F(d-1)
def phi(m,u,k):
    c={}
    return core.h_point(u,k,c)+(1-u)*core.ln_point(F(m-1),k,c)
def floor48(q): return F(core._decimal_bound(q,48,False))
def ceil48(q): return F(core._decimal_bound(q,48,True))

# Recompute N2-C.1 constants from v0.3 and compare archived proof tuple.
roots=core.isolate_roots_and_tuple(d,F(1),F(1,10**15))
vals=core.evaluate_joint_tuple(roots)
assert {k:core._fraction_to_string(v) for k,v in vals["proof_tuple"].items()}==D["constants"]["proof_tuple"]

# Check outer box outward coverage.
xmin_lo=F(core._decimal_bound(roots["xmin"].lo,24,False))
x0_hi=F(core._decimal_bound(roots["x0"].hi,24,True))
r0_lo=F(core._decimal_bound(vals["r0"].lo,24,False))
outer=(xmin_lo,x0_hi,F(1,3),x0_hi-r0_lo)
assert tuple(F(x) for x in D["algorithm"]["outer_box"])==outer

# Independently verify the 139-point residual F_2 upper grid.
grid={}
evidence=D["algorithm"]["F_grid"]
ln2=core.ln_point(F(2),terms,{})
assert len(evidence)==139
for j,e in enumerate(evidence):
    q=F(e["q"])
    assert q==j*step
    if j==0:
        assert q==0 and F(e["F_upper"])==1
        grid[q]=F(1)
        continue
    a,b=F(e["u_lo"]),F(e["u_hi"])
    k=e["terms"]
    assert F(1,2)<a<=b<1
    assert b-a<=width
    pa=phi(2,a,k);pb=phi(2,b,k)
    assert pa.lo>=q,("left root endpoint fails",j)
    assert pb.hi<=q,("right root endpoint fails",j)
    assert q<core.ln_point(F(2),k,{}).lo
    Fu=F(e["F_upper"])
    assert Fu==Pm(2,b)
    grid[q]=Fu
assert max(grid)<ln2.lo-F(1,10**4)
assert all(grid[q0]>=grid[q1] for q0,q1 in zip(sorted(grid),sorted(grid)[1:]))

# Verify upper feasible point independently.
xq=F(D["upper_point"]["x"]);tq=F(D["upper_point"]["t"])
assert roots["xmin"].hi<xq<roots["x0"].lo
assert tq>F(1,3)
assert xq-tq>vals["r0"].hi
fx=core.f_point(d,xq,24,{})
ht=core.h_point(tq,24,{})
assert ht.hi<fx.lo
v=(fx-ht)/(1-tq)
lnn=core.ln_point(F(n),24,{})
assert v.lo>0 and v.hi<lnn.lo
# F_2(v) lower bound at v.hi from a separate monotone root bracket.
lo_root,root_terms,root_levels = None,None,None
def isolate_target(target):
    base=24
    intervals=[(F(1,2),F(1))]
    level=0
    while True:
        k=base+level;cache={};kept=[]
        for a,b in intervals:
            pa=phi(2,a,k);pb=phi(2,b,k)
            if pb.lo>target or pa.hi<target: continue
            kept.append((a,b))
        assert kept
        a0=min(a for a,b in kept);b0=max(b for a,b in kept)
        if b0-a0<=F(1,10**13) and a0>F(1,2) and b0<1:
            return a0,b0,k,level+1
        nxt=[]
        for a,b in kept:
            mid=(a+b)/2;nxt.extend([(a,mid),(mid,b)])
        intervals=nxt;level+=1
a,b,k,lev=isolate_target(v.hi)
assert phi(2,a,k).lo>=v.hi and phi(2,b,k).hi<=v.hi
F_lower=Pm(2,a)
assert F_lower==F(D["upper_point"]["F_lower"])
U_check=Pd(3,xq)-tq*tq-(1-tq)**2*F_lower
assert U_check==U
assert U==F(D["upper_point"]["U_cert"])
# Stored outward decimals enclose exact point intervals.
def encloses_decimal(pair,iv):
    return F(pair[0])<=iv.lo and iv.hi<=F(pair[1])
assert encloses_decimal(D["upper_point"]["f_x"],fx)
assert encloses_decimal(D["upper_point"]["h_t"],ht)
assert encloses_decimal(D["upper_point"]["v"],v)

# Reconstruct every box interval and verify each pruning/lower-bound witness.
records=D["records"]
assert len(records)==D["certificate"]["record_count"]
byid={r["id"]:r for r in records}
assert len(byid)==len(records)
rootrec=byid[0]
assert rootrec["parent_id"] is None
assert tuple(F(z) for z in rootrec["box"])==outer
status_counts=Counter(r["status"] for r in records)
assert status_counts["SPLIT"]==D["certificate"]["processed_splits"]
assert status_counts["RETAINED"]==D["certificate"]["frontier_count"]
assert status_counts["PRUNED_UPPER"]==D["certificate"]["counts"]["pruned_upper"]
assert status_counts["PRUNED_C1"]==D["certificate"]["counts"]["pruned_C1"]
assert status_counts["PRUNED_C2"]==D["certificate"]["counts"]["pruned_C2"]
assert status_counts["PRUNED_V"]==D["certificate"]["counts"]["pruned_V"]

frontier=set(D["certificate"]["frontier_ids"])
assert frontier=={r["id"] for r in records if r["status"]=="RETAINED"}
assert len(frontier)==824
lower_frontier=[]
for r in records:
    bid=r["id"]
    box=tuple(F(z) for z in r["box"])
    xa,xb,ta,tb=box
    assert xa<=xb and ta<=tb
    if r["parent_id"] is not None:
        parent=byid[r["parent_id"]]
        assert r["depth"]==parent["depth"]+1
    status=r["status"]
    if status=="SPLIT":
        assert len(r["children"])==2
        c1,c2=(byid[i] for i in r["children"])
        assert c1["parent_id"]==bid and c2["parent_id"]==bid
        mid=F(r["mid"])
        if r["split"]=="x":
            assert tuple(F(z) for z in c1["box"])==(xa,mid,ta,tb)
            assert tuple(F(z) for z in c2["box"])==(mid,xb,ta,tb)
        else:
            assert r["split"]=="t"
            assert tuple(F(z) for z in c1["box"])==(xa,xb,ta,mid)
            assert tuple(F(z) for z in c2["box"])==(xa,xb,mid,tb)
    else:
        assert not r["children"]

    fI=core.f_interval(d,core.Interval(xa,xb),terms,{})
    hI=core.h_interval(core.Interval(ta,tb),terms,{})
    c1lower=ta-xb+r0_lo
    c2lower=hI.lo-fI.hi

    if status=="PRUNED_C1":
        stored=F(r["proof"]["C1_lower_floor_48"])
        assert c1lower>0 and stored<=c1lower and stored>0
        continue
    if status=="PRUNED_C2":
        stored=F(r["proof"]["C2_lower_floor_48"])
        assert c2lower>0 and stored<=c2lower and stored>0
        continue
    if status=="PRUNED_V":
        raise AssertionError("no PRUNED_V records expected in this run")

    # Recompute the same outward v and objective enclosure.
    den=core.Interval(1-tb,1-ta)
    vI=(fI-hI)/den
    assert vI.hi>=0 and vI.lo<=lnn.hi
    qlo=max(F(0),vI.lo)
    qhi=min(vI.hi,lnn.hi)
    j=int(qlo//step);qgrid=min(j*step,max(grid))
    flow=max(F(1,n),F(1)-qhi)
    fup=grid[qgrid]
    FI=core.Interval(flow,fup)
    PI=core.Interval(Pd(d,xa),Pd(d,xb))
    t2=core.Interval(ta*ta,tb*tb)
    omt2=core.Interval((1-tb)**2,(1-ta)**2)
    GI=PI-t2-omt2*FI
    gl=GI.lo
    stored=F(r["lower_floor_48"])
    assert stored<=gl

    if status in ("SPLIT","RETAINED"):
        pr=r["proof"]
        assert F(pr["C1_lower_floor_48"])<=c1lower
        assert F(pr["C2_lower_floor_48"])<=c2lower
        assert F(pr["v_lo_floor_48"])<=vI.lo
        assert F(pr["v_hi_ceil_48"])>=vI.hi
        assert F(pr["qlo_floor_48"])<=qlo
        assert F(pr["qhi_ceil_48"])>=qhi
        assert F(pr["qgrid"])==qgrid
        assert F(pr["F_lo_floor_48"])<=FI.lo
        assert F(pr["F_hi_ceil_48"])>=FI.hi
    if status=="PRUNED_UPPER":
        assert gl>=U
        assert stored>=U
    if status=="RETAINED":
        lower_frontier.append(stored)

# Every split node has exactly two children; tree has one root and 2 children per split.
assert len(records)==1+2*D["certificate"]["processed_splits"]
assert sum(1 for r in records if r["parent_id"] is None)==1
# The frontier lower bound is no larger than every stored frontier lower witness.
min_frontier_floor=min(lower_frontier)
assert L<=min_frontier_floor
assert L>0 and U-L<=tol
assert F(D["certificate"]["gap"])==U-L

records_sha=hashlib.sha256(json.dumps(D["records"],ensure_ascii=False,separators=(",",":")).encode("utf-8")).hexdigest()
assert records_sha=="9d198e12ba25529da1375418d94a2701e133f0b60db2acc0a9d6d2bf2f49be78"
print(json.dumps({
 "audit":"PASS",
 "source_sha256":D["source"]["script_sha256"],
 "records_sha256":records_sha,
 "grid_roots_verified":len(grid),
 "boxes_verified":len(records),
 "tree_splits":D["certificate"]["processed_splits"],
 "frontier":len(frontier),
 "pruned_C1":status_counts["PRUNED_C1"],
 "pruned_C2":status_counts["PRUNED_C2"],
 "pruned_upper":status_counts["PRUNED_UPPER"],
 "L_cert":str(L),
 "U_cert":str(U),
 "gap":str(U-L),
 "tolerance":str(tol),
 "min_frontier_floor48":str(min_frontier_floor)
},indent=2))
