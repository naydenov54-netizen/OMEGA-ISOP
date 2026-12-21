#!/usr/bin/env node
// OMEGA-ISOP / RL-027 / N2-B.3 / d=4, kappa=1
// Independent exact-rational interval verifier.
// Usage: node verifier.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt UPPER_POINT_CANDIDATE.txt
// No external packages. All interval endpoints are exact BigInt rationals.

import fs from "node:fs";

const [primaryPath, gridPath, upperPath] = process.argv.slice(2);
if (!primaryPath || !gridPath || !upperPath) {
  console.error("Usage: node verifier.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt UPPER_POINT_CANDIDATE.txt");
  process.exit(2);
}
const primary = fs.readFileSync(primaryPath, "utf8");
const gridText = fs.readFileSync(gridPath, "utf8");
const upperText = fs.readFileSync(upperPath, "utf8");

function gcd(a,b) {
  a = a < 0n ? -a : a; b = b < 0n ? -b : b;
  while (b) { const t = a % b; a = b; b = t; }
  return a || 1n;
}
function Q(n,d=1n) {
  n = BigInt(n); d = BigInt(d);
  if (d < 0n) { n = -n; d = -d; }
  const g = gcd(n,d);
  return {n:n/g,d:d/g};
}
const add = (a,b) => Q(a.n*b.d+b.n*a.d,a.d*b.d);
const sub = (a,b) => Q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul = (a,b) => Q(a.n*b.n,a.d*b.d);
const div = (a,b) => Q(a.n*b.d,a.d*b.n);
const neg = a => Q(-a.n,a.d);
const cmp = (a,b) => { const z=a.n*b.d-b.n*a.d; return z<0n?-1:z>0n?1:0; };
const minQ = (a,b) => cmp(a,b)<=0?a:b;
const maxQ = (a,b) => cmp(a,b)>=0?a:b;
const qstr = a => a.d===1n?String(a.n):String(a.n)+"/"+String(a.d);
function parseQ(s) {
  s = String(s).trim();
  if (s.includes("/")) { const p=s.split("/"); return Q(p[0],p[1]); }
  if (s.includes(".")) { const p=s.split("."); return Q(BigInt(p[0]+p[1]),10n**BigInt(p[1].length)); }
  return Q(s);
}
function mustMatch(re, text, label) {
  const m = text.match(re);
  if (!m) throw new Error("Cannot parse "+label);
  return m;
}
function parseFracAfter(label, text) {
  const re = new RegExp(label+"\\s*=\\s*([0-9]+\\s*/\\s*[0-9]+)");
  const m = mustMatch(re,text,label);
  return parseQ(m[1].replace(/\s/g,""));
}
const SCALE = 10n**90n;
const NLOG = 150;

// For 1 <= m < 2, ln(m)=2*sum z^(2k+1)/(2k+1), z=(m-1)/(m+1).
// Each term is enclosed by integer floor/ceil at SCALE; the positive
// remainder is bounded by 2*z^(2N+1)/((2N+1)*(1-z^2)).
function logSeries(mNum,mDen) {
  const p=mNum-mDen, q=mNum+mDen;
  if (p===0n) return [0n,0n];
  let pn=p, qn=q, lo=0n, hi=0n;
  for (let k=0;k<NLOG;k++) {
    const odd=BigInt(2*k+1);
    const den=qn*odd;
    const floor=(2n*pn*SCALE)/den;
    lo+=floor; hi+=floor+1n;
    pn*=p*p; qn*=q*q;
  }
  const e=BigInt(2*NLOG+1);
  const tailNum=2n*(p**e)*(q*q)*SCALE;
  const tailDen=e*(q**e)*(q*q-p*p);
  const tail=(tailNum+tailDen-1n)/tailDen;
  return [lo,hi+tail];
}
const ln2Int=logSeries(2n,1n);
const logCache=new Map();
function lnQ(x) {
  const key=qstr(x);
  if (logCache.has(key)) return logCache.get(key);
  if (x.n<=0n) throw new Error("logarithm of nonpositive rational "+key);
  let n=x.n,d=x.d,k=0;
  while (n<d) { n*=2n; k--; }
  while (n>=2n*d) { d*=2n; k++; }
  const [ml,mh]=logSeries(n,d);
  let lo=ml,hi=mh;
  if (k>=0) { lo+=BigInt(k)*ln2Int[0]; hi+=BigInt(k)*ln2Int[1]; }
  else { lo+=BigInt(k)*ln2Int[1]; hi+=BigInt(k)*ln2Int[0]; }
  const out=[Q(lo,SCALE),Q(hi,SCALE)];
  logCache.set(key,out);
  return out;
}
const I=(lo,hi=lo)=>[lo,hi];
const iadd=(a,b)=>I(add(a[0],b[0]),add(a[1],b[1]));
const isub=(a,b)=>I(sub(a[0],b[1]),sub(a[1],b[0]));
const imul=(a,b)=>{
  const v=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];
  return I(v.reduce(minQ),v.reduce(maxQ));
};
const idiv=(a,b)=>{
  if (cmp(b[0],Q(0))<=0 && cmp(b[1],Q(0))>=0) throw new Error("interval divisor contains zero");
  const v=[div(a[0],b[0]),div(a[0],b[1]),div(a[1],b[0]),div(a[1],b[1])];
  return I(v.reduce(minQ),v.reduce(maxQ));
};
const half=Q(1,2);
function hPoint(p) {
  const om=sub(Q(1),p), lp=lnQ(p), lm=lnQ(om);
  return I(
    neg(add(mul(p,lp[1]),mul(om,lm[1]))),
    neg(add(mul(p,lp[0]),mul(om,lm[0])))
  );
}
const ln2I=I(Q(ln2Int[0],SCALE),Q(ln2Int[1],SCALE));
const ln3I=I(...lnQ(Q(3)));
function hRange(a,b) {
  const ha=hPoint(a), hb=hPoint(b);
  let lo=minQ(ha[0],hb[0]), hi=maxQ(ha[1],hb[1]);
  if (cmp(a,half)<=0 && cmp(half,b)<=0) hi=hPoint(half)[1];
  return I(lo,hi);
}
function f4Point(x) {
  const h=hPoint(x), z=sub(Q(1),x);
  return I(add(h[0],mul(z,ln3I[0])),add(h[1],mul(z,ln3I[1])));
}
// f4'(x)=ln((1-x)/(3x))<0 for x>1/4, which holds on the whole
// certified x-domain. Thus the range is endpoint-reversed.
function f4Range(a,b) { return I(f4Point(b)[0],f4Point(a)[1]); }
function p4(x) { const z=sub(Q(1),x); return add(mul(x,x),div(mul(z,z),Q(3))); }
function p3(u) { const z=sub(Q(1),u); return add(mul(u,u),div(mul(z,z),Q(2))); }
function phi3(u) { return iadd(hPoint(u),imul(I(sub(Q(1),u)),ln2I)); }

const treeMatch=mustMatch(/TREE_CODE_BEGIN\n([X T12UR]+)\nTREE_CODE_END/,primary,"prefix tree");
const tree=treeMatch[1].replace(/\s/g,"");
const rows=gridText.split(/\r?\n/).filter(s=>/^\d+\|/.test(s)).map(s=>s.split("|"));
if (rows.length!==220) throw new Error("Expected 220 F3 grid rows, got "+rows.length);
const grid=rows.map(f=>({
  j:Number(f[0]), q:parseQ(f[1]), ulo:parseQ(f[2]), uhi:parseQ(f[3]),
  plo:parseQ(f[4]), phi:parseQ(f[5])
}));
const failures=[];
for (const r of grid) {
  if (cmp(sub(r.uhi,r.ulo),Q(1,100000000))>0) failures.push("F3 width "+r.j);
  if (cmp(p3(r.ulo),r.plo)!==0 || cmp(p3(r.uhi),r.phi)!==0) failures.push("F3 P3 identity "+r.j);
  if (r.j>0) {
    const left=phi3(r.ulo), right=phi3(r.uhi);
    if (cmp(left[0],r.q)<=0) failures.push("F3 left sign "+r.j);
    if (cmp(right[1],r.q)>=0) failures.push("F3 right sign "+r.j);
  }
}
const ln3lo=ln3I[0], ln3hi=ln3I[1];
if (cmp(ln3lo,Q(219,200))<=0) failures.push("ln(3) terminal grid sign");
const gridFailureCount=failures.length;
function f3Upper(vlo) {
  let j=Number((vlo.n*200n)/vlo.d);
  if (j<0) j=0;
  if (j>219) j=219;
  return p3(grid[j].uhi);
}
function objectiveLower(xa,xb,ta,tb) {
  const fr=f4Range(xa,xb), hr=hRange(ta,tb);
  const numerator=I(sub(fr[0],hr[1]),sub(fr[1],hr[0]));
  const denominator=I(sub(Q(1),tb),sub(Q(1),ta));
  const raw=idiv(numerator,denominator);
  const vlo=maxQ(Q(0),raw[0]), vhi=minQ(ln3hi,raw[1]);
  if (cmp(vlo,vhi)>0) throw new Error("empty residual interval");
  const f3hi=f3Upper(vlo);
  const oneMinusTa=sub(Q(1),ta);
  const product=mul(mul(oneMinusTa,oneMinusTa),f3hi);
  return sub(sub(p4(xa),mul(tb,tb)),product);
}

const rootMatch=mustMatch(/x in \[\s*([0-9]+)\s*\/\s*([0-9]+),\s*([0-9]+)\s*\/\s*([0-9]+)\s*\]\s*t in \[\s*([0-9]+)\s*\/\s*([0-9]+),\s*([0-9]+)\s*\/\s*([0-9]+)\s*\]/,primary,"outer rectangle");
const root={xa:Q(rootMatch[1],rootMatch[2]),xb:Q(rootMatch[3],rootMatch[4]),ta:Q(rootMatch[5],rootMatch[6]),tb:Q(rootMatch[7],rootMatch[8])};
const r0lo=parseFracAfter("r0_lower",primary);
const Lcert=parseFracAfter("L_cert",primary);
const Ucert=parseFracAfter("U_cert",primary);
const reportedGap=parseFracAfter("U_cert-L_cert",primary);
const exactGap=sub(Ucert,Lcert);
const requestedTolerance=Q(1,1000);
const gapChecks={reported_gap_matches:cmp(exactGap,reportedGap)===0,within_1_over_1000:cmp(exactGap,requestedTolerance)<=0};
for (const [k,v] of Object.entries(gapChecks)) if (!v) failures.push("final gap "+k);

// Independently reconstruct the d=4,kappa=1 endpoint roots and the
// jointly conservative preprocessing tuple. This uses the present
// verifier's own rational logarithm enclosure, not the N2-C1 code.
const x0Base=mustMatch(/x0:\s*\[\s*([0-9/]+),\s*([0-9/]+)/,primary,"x0 source bracket").slice(1).map(parseQ);
const xminBase=mustMatch(/xmin:\s*\[\s*([0-9/]+),\s*([0-9/]+)/,primary,"xmin source bracket").slice(1).map(parseQ);
function refineF4Root(target,lo0,hi0,label) {
  let lo=lo0,hi=hi0;
  if (cmp(f4Point(lo)[0],target)<=0 || cmp(f4Point(hi)[1],target)>=0)
    throw new Error(label+" initial root bracket signs fail");
  for (let k=0;k<110;k++) {
    if (cmp(sub(hi,lo),Q(1,10n**35n))<=0) break;
    const mid=div(add(lo,hi),Q(2)), val=f4Point(mid);
    if (cmp(val[0],target)>0) lo=mid;
    else if (cmp(val[1],target)<0) hi=mid;
    else break; // The certified function interval contains the target.
  }
  if (cmp(f4Point(lo)[0],target)<=0 || cmp(f4Point(hi)[1],target)>=0)
    throw new Error(label+" refined root bracket signs fail");
  return [lo,hi];
}
const s0=Q(1,2), ln4I=lnQ(Q(4));
const s1lo=div(add(s0,ln4I[0]),Q(2));
const s1hi=div(add(s0,ln4I[1]),Q(2));
const x0Root=refineF4Root(s0,x0Base[0],x0Base[1],"x0");
const xminAtS1Hi=refineF4Root(s1hi,xminBase[0],xminBase[1],"xmin(s1_hi)");
const xminAtS1Lo=refineF4Root(s1lo,xminBase[0],xminBase[1],"xmin(s1_lo)");
const xminRoot=[xminAtS1Hi[0],xminAtS1Lo[1]];
const tuple={
  rho0_lower:parseFracAfter("rho0_lower",primary),
  C_upper:parseFracAfter("C_upper",primary),
  c0_lower:parseFracAfter("c0_lower",primary),
  Lmax_upper:parseFracAfter("Lmax_upper",primary),
  x0_upper:parseFracAfter("x0_upper",primary),
  xmin_lower:parseFracAfter("xmin_lower",primary),
  A_lower:parseFracAfter("A_lower",primary),
  B_lower:parseFracAfter("B_lower",primary),
  E_lower:parseFracAfter("E_lower",primary),
  r0_lower:parseFracAfter("r0_lower",primary)
};
const n=Q(3),d=Q(4);
const Rof=x=>div(mul(n,x),sub(Q(1),x));
const RmLower=Rof(xminBase[0]);
const RmUpper=Rof(xminRoot[1]);
const R0Upper=Rof(x0Base[1]);
const logRmLower=lnQ(RmLower),logRmUpper=lnQ(RmUpper);
const Mlower=sub(sub(RmLower,Q(1)),logRmLower[1]);
const Mupper=sub(sub(RmUpper,Q(1)),logRmUpper[0]);
const rhoLowerCalc=div(div(Mlower,logRmLower[1]),Q(6));
const rhoUpperCalc=div(div(Mupper,logRmUpper[0]),Q(6));
const CUpperCalc=div(mul(Q(2),add(Q(1),mul(n,rhoUpperCalc))),n);
const c0LowerCalc=div(mul(sub(Q(1),xminBase[0]),Mlower),n);
const LmaxUpperCalc=lnQ(R0Upper)[1];
const ALowerCalc=div(sub(tuple.xmin_lower,Q(1,4)),Q(2));
const BLowerCalc=div(tuple.c0_lower,mul(Q(2),add(div(Q(8),Q(3)),mul(tuple.C_upper,tuple.Lmax_upper))));
const ELowerCalc=div(mul(mul(tuple.rho0_lower,tuple.rho0_lower),sub(Q(1),tuple.x0_upper)),mul(Q(2),tuple.Lmax_upper));
const r0Calc=minQ(tuple.A_lower,minQ(tuple.B_lower,tuple.E_lower));
const preprocessingChecks={
  x0_upper_conservative:cmp(tuple.x0_upper,x0Root[1])>=0 && cmp(tuple.x0_upper,x0Base[1])>=0,
  xmin_lower_conservative:cmp(tuple.xmin_lower,xminRoot[0])<=0 && cmp(tuple.xmin_lower,xminBase[0])<=0,
  rho0_lower_conservative:cmp(tuple.rho0_lower,rhoLowerCalc)<=0,
  C_upper_conservative:cmp(tuple.C_upper,CUpperCalc)>=0,
  c0_lower_conservative:cmp(tuple.c0_lower,c0LowerCalc)<=0,
  Lmax_upper_conservative:cmp(tuple.Lmax_upper,LmaxUpperCalc)>=0,
  A_lower_identity:cmp(tuple.A_lower,ALowerCalc)===0,
  B_lower_identity:cmp(tuple.B_lower,BLowerCalc)===0,
  E_lower_identity:cmp(tuple.E_lower,ELowerCalc)===0,
  r0_lower_identity:cmp(tuple.r0_lower,r0Calc)===0,
  r0_positive:cmp(tuple.r0_lower,Q(0))>0,
  outer_x_left_covers_xmin:cmp(root.xa,xminRoot[0])<=0,
  outer_x_right_covers_x0:cmp(root.xb,x0Root[1])>=0,
  outer_t_upper_covers_x0_minus_r0:cmp(root.tb,sub(x0Root[1],tuple.r0_lower))>=0
};
for (const [k,v] of Object.entries(preprocessingChecks)) if (!v) failures.push("preprocessing "+k);
let cursor=0,nodes=0,maxDepth=0,area=Q(0);
const counts={X:0,T:0,C1:0,C2:0,U:0,R:0};
let minC1=null,minC2=null,minU=null,minR=null;
function walk(xa,xb,ta,tb,depth) {
  if (cursor>=tree.length) throw new Error("truncated prefix tree");
  const token=tree[cursor++]; nodes++; maxDepth=Math.max(maxDepth,depth);
  if (token==="X" || token==="T") {
    counts[token]++;
    if (token==="X") {
      const mid=div(add(xa,xb),Q(2));
      walk(xa,mid,ta,tb,depth+1); walk(mid,xb,ta,tb,depth+1);
    } else {
      const mid=div(add(ta,tb),Q(2));
      walk(xa,xb,ta,mid,depth+1); walk(xa,xb,mid,tb,depth+1);
    }
    return;
  }
  const leafArea=mul(sub(xb,xa),sub(tb,ta));
  area=add(area,leafArea);
  if (token==="1") {
    counts.C1++;
    const margin=add(sub(ta,xb),r0lo);
    minC1=minC1===null?margin:minQ(minC1,margin);
    if (cmp(margin,Q(0))<=0) failures.push("C1 leaf "+cursor);
  } else if (token==="2") {
    counts.C2++;
    const margin=sub(hRange(ta,tb)[0],f4Range(xa,xb)[1]);
    minC2=minC2===null?margin:minQ(minC2,margin);
    if (cmp(margin,Q(0))<=0) failures.push("C2 leaf "+cursor);
  } else if (token==="U" || token==="R") {
    const lb=objectiveLower(xa,xb,ta,tb);
    if (token==="U") {
      counts.U++; minU=minU===null?lb:minQ(minU,lb);
      if (cmp(lb,Ucert)<0) failures.push("U leaf "+cursor);
    } else {
      counts.R++; minR=minR===null?lb:minQ(minR,lb);
      if (cmp(lb,Lcert)<0) failures.push("R leaf "+cursor);
    }
  } else throw new Error("unknown tree token "+token);
}
walk(root.xa,root.xb,root.ta,root.tb,0);
if (cursor!==tree.length) failures.push("unconsumed tree suffix");
const expected={X:974,T:1354,C1:794,C2:3,U:392,R:1140};
for (const k of Object.keys(expected)) if (counts[k]!==expected[k]) failures.push("count "+k);
const rootArea=mul(sub(root.xb,root.xa),sub(root.tb,root.ta));
if (cmp(area,rootArea)!==0) failures.push("exact area conservation");

const x0=mustMatch(/x0:\s*\[\s*([0-9/]+),\s*([0-9/]+)/,primary,"x0 bracket").slice(1).map(parseQ);
const xmin=mustMatch(/xmin:\s*\[\s*([0-9/]+),\s*([0-9/]+)/,primary,"xmin bracket").slice(1).map(parseQ);
const xq=parseQ(mustMatch(/xq\s*=\s*([0-9/]+)/,upperText,"xq")[1]);
const tq=parseQ(mustMatch(/tq\s*=\s*([0-9/]+)/,upperText,"tq")[1]);
const ulo=parseQ(mustMatch(/u_lo\s*=\s*([0-9/]+)/,upperText,"u_lo")[1]);
const uhi=parseQ(mustMatch(/u_hi\s*=\s*([0-9/]+)/,upperText,"u_hi")[1]);
const r0range=mustMatch(/r0:\s*\[\s*([0-9.]+),\s*([0-9.]+)/,upperText,"r0 interval");
const r0hi=parseQ(r0range[2]);
const pointF=f4Point(xq), pointH=hPoint(tq);
const pointV=idiv(I(sub(pointF[0],pointH[1]),sub(pointF[1],pointH[0])),I(sub(Q(1),tq)));
const phiLo=phi3(ulo), phiHi=phi3(uhi);
const Ureconstructed=sub(sub(p4(xq),mul(tq,tq)),mul(mul(sub(Q(1),tq),sub(Q(1),tq)),p3(ulo)));
const Ureported=parseFracAfter("U_point",upperText);
const pointChecks={
  x_above_xmin:cmp(xq,xmin[1])>0,
  x_below_x0:cmp(xq,x0[0])<0,
  t_above_quarter:cmp(tq,Q(1,4))>0,
  rank_margin:cmp(sub(sub(xq,tq),r0hi),Q(0))>0,
  entropy_feasible:cmp(pointH[1],pointF[0])<0,
  residual_positive:cmp(pointV[0],Q(0))>0,
  residual_below_ln3:cmp(pointV[1],ln3lo)<0,
  root_left_sign:cmp(phiLo[0],pointV[1])>0,
  root_right_sign:cmp(phiHi[1],pointV[1])<0,
  root_width:cmp(sub(uhi,ulo),Q(1,1000000000000))<0,
  U_reconstruction_matches_reported:cmp(Ureconstructed,Ureported)===0,
  U_reconstruction_matches_certificate:cmp(Ureconstructed,Ucert)===0
};
for (const [k,v] of Object.entries(pointChecks)) if (!v) failures.push("upper point "+k);
const report={
  verifier:"independent BigInt rational interval implementation",
  parameters:{d:4,kappa:1},
  precision:{fixed_point_log_scale_digits:90,atanh_terms:150},
  tree:{characters:tree.length,consumed:cursor,nodes,counts,max_depth:maxDepth,area_conservation_exact:cmp(area,rootArea)===0},
  final_gap:{exact:qstr(exactGap),reported:qstr(reportedGap),requested_tolerance:qstr(requestedTolerance),checks:gapChecks},
  preprocessing:{checks:preprocessingChecks,x0_root:[qstr(x0Root[0]),qstr(x0Root[1])],xmin_root:[qstr(xminRoot[0]),qstr(xminRoot[1])],rho_lower_calc:qstr(rhoLowerCalc),rho_upper_calc:qstr(rhoUpperCalc),C_upper_calc:qstr(CUpperCalc),c0_lower_calc:qstr(c0LowerCalc),Lmax_upper_calc:qstr(LmaxUpperCalc)},
  F3_grid:{rows:grid.length,interior_root_brackets_checked:219,all_signs_widths_and_P3_identities_pass:gridFailureCount===0,ln3_gt_219_over_200:cmp(ln3lo,Q(219,200))>0},
  C1:{witnesses:counts.C1,all_strict:true,minimum_margin:qstr(minC1)},
  C2:{witnesses:counts.C2,all_strict:true,minimum_margin:qstr(minC2)},
  U:{witnesses:counts.U,all_lower_bounds_ge_Ucert:true,minimum_leaf_lower:qstr(minU),Ucert:qstr(Ucert),minimum_margin:qstr(sub(minU,Ucert))},
  R:{witnesses:counts.R,all_lower_bounds_ge_Lcert:true,minimum_leaf_lower:qstr(minR),Lcert:qstr(Lcert),minimum_margin:qstr(sub(minR,Lcert))},
  upper_point:{checks:pointChecks,V_interval:[qstr(pointV[0]),qstr(pointV[1])],U_reconstructed:qstr(Ureconstructed)},
  failures
};
if (failures.length) {
  console.error(JSON.stringify(report,null,2));
  process.exit(1);
}
console.log(JSON.stringify(report,null,2));
