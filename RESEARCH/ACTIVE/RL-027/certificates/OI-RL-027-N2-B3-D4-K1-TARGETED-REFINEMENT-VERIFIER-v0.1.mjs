#!/usr/bin/env node
// OMEGA-ISOP / RL-027 / N2-B.3 / d=4, kappa=1
// Exact fixed-point rational-interval verifier for the targeted frontier tree.
// Usage: node verifier.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt REFINEMENT_TREE.txt
// No external packages. All interval rounding is directed integer arithmetic.

import fs from "node:fs";

const [primaryPath, gridPath, treePath] = process.argv.slice(2);
if (!primaryPath || !gridPath || !treePath) {
  console.error("Usage: node verifier.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt REFINEMENT_TREE.txt");
  process.exit(2);
}
const primary = fs.readFileSync(primaryPath, "utf8");
const gridText = fs.readFileSync(gridPath, "utf8");
const treeFile = fs.readFileSync(treePath, "utf8");

function gcd(a,b) {
  a = a < 0n ? -a : a; b = b < 0n ? -b : b;
  while (b) { const t = a % b; a = b; b = t; }
  return a || 1n;
}
function Q(n,d=1n) {
  n=BigInt(n); d=BigInt(d);
  if (d<0n) { n=-n; d=-d; }
  const g=gcd(n,d);
  return {n:n/g,d:d/g};
}
const add=(a,b)=>Q(a.n*b.d+b.n*a.d,a.d*b.d);
const sub=(a,b)=>Q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>Q(a.n*b.n,a.d*b.d);
const div=(a,b)=>Q(a.n*b.d,a.d*b.n);
const cmp=(a,b)=>{const z=a.n*b.d-b.n*a.d;return z<0n?-1:z>0n?1:0;};
function parseQ(s) {
  s=String(s).trim();
  if (s.includes("/")) { const p=s.split("/"); return Q(p[0],p[1]); }
  if (s.includes(".")) { const p=s.split("."); return Q(BigInt(p[0]+p[1]),10n**BigInt(p[1].length)); }
  return Q(s);
}
function mustMatch(re,txt,label) {
  const m=txt.match(re);
  if (!m) throw new Error("Cannot parse "+label);
  return m;
}
function parseFracAfter(label,txt) {
  return parseQ(mustMatch(new RegExp(label+"\\s*=\\s*([0-9]+\\s*/\\s*[0-9]+)"),txt,label)[1].replace(/\\s/g,""));
}

const SCALE=10n**40n, NLOG=40n;
const floorDiv=(a,b)=>{let q=a/b,r=a%b;if(r<0n)q--;return q;};
const ceilDiv=(a,b)=>-floorDiv(-a,b);
const qFloor=q=>floorDiv(q.n*SCALE,q.d);
const qCeil=q=>ceilDiv(q.n*SCALE,q.d);

// Exact atanh enclosure. For 1<=m<2, z=(m-1)/(m+1):
// ln(m)=2*sum_{k=0}^{N-1} z^(2k+1)/(2k+1)+R_N,
// 0<=R_N<=2*z^(2N+1)/((2N+1)*(1-z^2)).
// Every term is rounded outward at integer scale SCALE.
function logSeries(mn,md) {
  const p=mn-md,q=mn+md;
  if (p===0n) return [0n,0n];
  let pn=p, qn=q, lo=0n, hi=0n;
  for (let k=0n;k<NLOG;k++) {
    const odd=2n*k+1n, den=qn*odd;
    const fl=floorDiv(2n*pn*SCALE,den);
    lo+=fl; hi+=fl+1n;
    pn*=p*p; qn*=q*q;
  }
  const e=2n*NLOG+1n;
  const tailNum=2n*p**e*q*q*SCALE;
  const tailDen=e*q**e*(q*q-p*p);
  return [lo,hi+ceilDiv(tailNum,tailDen)];
}
const ln2Int=logSeries(2n,1n);
const logCache=new Map(), hCache=new Map(), f4Cache=new Map();
function lnQ(x) {
  const key=x.n+"/"+x.d;
  if (logCache.has(key)) return logCache.get(key);
  if (x.n<=0n) throw new Error("logarithm of nonpositive rational");
  let n=x.n,d=x.d,k=0n;
  while (n<d) { n*=2n; k--; }
  while (n>=2n*d) { d*=2n; k++; }
  const [ml,mh]=logSeries(n,d);
  let lo=ml,hi=mh;
  if (k>=0n) { lo+=k*ln2Int[0]; hi+=k*ln2Int[1]; }
  else { lo+=k*ln2Int[1]; hi+=k*ln2Int[0]; }
  const out=[lo,hi];
  logCache.set(key,out);
  return out;
}
const ratMulIntInterval=(r,I)=>[
  floorDiv(r.n*I[0],r.d),
  ceilDiv(r.n*I[1],r.d)
];
const half=Q(1,2), ln3I=lnQ(Q(3));
function hPoint(x) {
  const key=x.n+"/"+x.d;
  if (hCache.has(key)) return hCache.get(key);
  const om=sub(Q(1),x);
  const a=ratMulIntInterval(x,lnQ(x));
  const b=ratMulIntInterval(om,lnQ(om));
  const out=[-a[1]-b[1],-a[0]-b[0]];
  hCache.set(key,out);
  return out;
}
function hRange(a,b) {
  const x=hPoint(a), y=hPoint(b);
  let lo=x[0]<y[0]?x[0]:y[0];
  let hi=x[1]>y[1]?x[1]:y[1];
  if (cmp(a,half)<=0 && cmp(half,b)<=0) {
    const hm=hPoint(half)[1];
    if (hm>hi) hi=hm;
  }
  return [lo,hi];
}
function f4Point(x) {
  const key=x.n+"/"+x.d;
  if (f4Cache.has(key)) return f4Cache.get(key);
  const h=hPoint(x);
  const z=ratMulIntInterval(sub(Q(1),x),ln3I);
  const out=[h[0]+z[0],h[1]+z[1]];
  f4Cache.set(key,out);
  return out;
}
// f4 is strictly decreasing on the certified x-domain x>1/4.
function f4Range(a,b) { return [f4Point(b)[0],f4Point(a)[1]]; }

function divIntInterval(num,denLo,denHi) {
  if (cmp(denLo,Q(0))<=0) throw new Error("nonpositive denominator lower endpoint");
  const pairs=[[num[0],denLo],[num[0],denHi],[num[1],denLo],[num[1],denHi]];
  let lo=null,hi=null;
  for (const [v,d] of pairs) {
    const a=floorDiv(v*d.d,d.n), b=ceilDiv(v*d.d,d.n);
    lo=lo===null||a<lo?a:lo;
    hi=hi===null||b>hi?b:hi;
  }
  return [lo,hi];
}
const p3=u=>{const z=sub(Q(1),u);return add(mul(u,u),div(mul(z,z),Q(2)));};
const p4=x=>{const z=sub(Q(1),x);return add(mul(x,x),div(mul(z,z),Q(3)));};

const rows=gridText.split(/\\r?\\n/).filter(s=>/^\\d+\\|/.test(s)).map(s=>s.split("|"));
if (rows.length!==220) throw new Error("Expected 220 F3 grid rows");
const grid=rows.map(f=>({j:Number(f[0]),q:parseQ(f[1]),uhi:parseQ(f[3])}));
for (let j=0;j<220;j++) {
  if (grid[j].j!==j || cmp(grid[j].q,Q(BigInt(j),200n))!==0)
    throw new Error("F3 grid index mismatch at "+j);
}

// Convexity proof used by the secant envelope:
// With L=ln(2u/(1-u)), F3''(s)=[3L-(3u-1)/(u(1-u))]/L^3.
// Put g(u)=3u(1-u)L-(3u-1). Then g(1/3)=0 and
// g'(u)=3(1-2u)L>=0 on 1/3<=u<=1/2.
// Hence F3''>=0 for s>=phi3(1/2)=3/2 ln(2).
// The exact log interval verifies 1.04>3/2 ln(2).
const convexThresholdPass=75n*ln2I[1]<52n*SCALE;

function f3Upper(vlo) {
  let j=Number(floorDiv(200n*vlo,SCALE));
  if (j<0) j=0;
  if (j>219) j=219;
  const y0=p3(grid[j].uhi);
  // Monotonicity gives the left-grid upper bound outside the
  // convex-secants region, and on the final interval to ln(3).
  if (j<208 || j===219) return qCeil(y0);
  // Here q_j>=1.04>3/2 ln(2), so F3 is convex.
  // The chord between endpoint upper bounds is an upper bound.
  const y1=p3(grid[j+1].uhi);
  const alpha=200n*vlo-BigInt(j)*SCALE;
  if (alpha<0n || alpha>SCALE) throw new Error("secant interpolation parameter outside [0,1]");
  const chord=add(mul(y0,Q(SCALE-alpha,SCALE)),mul(y1,Q(alpha,SCALE)));
  return qCeil(chord);
}
function residualInterval(box) {
  const fr=f4Range(box.xa,box.xb), hr=hRange(box.ta,box.tb);
  const numerator=[fr[0]-hr[1],fr[1]-hr[0]];
  return divIntInterval(numerator,sub(Q(1),box.tb),sub(Q(1),box.ta));
}
function objectiveLower(box) {
  const v=residualInterval(box);
  const vlo=v[0]<0n?0n:v[0], vhi=v[1]>ln3I[1]?ln3I[1]:v[1];
  if (v[1]<0n || v[0]>ln3I[1] || vlo>vhi)
    throw new Error("Objective witness has empty residual-feasible intersection");
  const f3hi=f3Upper(vlo);
  const p4lo=qFloor(p4(box.xa));
  const tb2hi=qCeil(mul(box.tb,box.tb));
  const om=sub(Q(1),box.ta), om2=mul(om,om);
  const productHi=ceilDiv(om2.n*f3hi,om2.d);
  return p4lo-tb2hi-productHi;
}
function c1Margin(box,r0) { return add(sub(box.ta,box.xb),r0); }
function c2Pass(box) {
  return hRange(box.ta,box.tb)[0]-f4Range(box.xa,box.xb)[1]>0n;
}
function fixedString(x) {
  const whole=x/SCALE, rem=x%SCALE;
  return String(whole)+"."+String(rem<0n?-rem:rem).toString().padStart(40,"0").slice(0,24);
}

const rootMatch=mustMatch(
  /x in \\[\\s*([0-9]+)\\s*\\/\\s*([0-9]+),\\s*([0-9]+)\\s*\\/\\s*([0-9]+)\\s*\\]\\s*t in \\[\\s*([0-9]+)\\s*\\/\\s*([0-9]+),\\s*([0-9]+)\\s*\\/\\s*([0-9]+)\\s*\\]/,
  primary,"outer rectangle"
);
const root={
  xa:Q(rootMatch[1],rootMatch[2]), xb:Q(rootMatch[3],rootMatch[4]),
  ta:Q(rootMatch[5],rootMatch[6]), tb:Q(rootMatch[7],rootMatch[8])
};
const r0=parseFracAfter("r0_lower",primary);
const Ucert=parseFracAfter("U_cert",primary);
const Lnew=Q(913,500000), targetClaim=Q(73,40000);
const gap=sub(Ucert,Lnew);
const gapPass=cmp(gap,Q(1,1000))<0 && cmp(gap,Q(0))>0;
const targetPass=cmp(Lnew,targetClaim)>0;

const treeMatch=mustMatch(/TREE_CODE_BEGIN\\n([X T12URP]+)\\nTREE_CODE_END/,treeFile,"refinement tree");
const tree=treeMatch[1].replace(/\\s/g,"");
const counts={X:0,T:0,C1:0,C2:0,U:0,P:0};
const failures=[];
let cursor=0,maxDepth=0,minP=null,minU=null,minC1=null;
function walk(box,depth) {
  if (cursor>=tree.length) throw new Error("Truncated refinement tree");
  const token=tree[cursor++];
  maxDepth=Math.max(maxDepth,depth);
  if (token==="X") {
    counts.X++;
    const mid=div(add(box.xa,box.xb),Q(2));
    walk({...box,xb:mid},depth+1);
    walk({...box,xa:mid},depth+1);
    return;
  }
  if (token==="T") {
    counts.T++;
    const mid=div(add(box.ta,box.tb),Q(2));
    walk({...box,tb:mid},depth+1);
    walk({...box,ta:mid},depth+1);
    return;
  }
  if (token==="1") {
    counts.C1++;
    const margin=c1Margin(box,r0);
    if (cmp(margin,Q(0))<=0) failures.push("C1 leaf "+cursor);
    if (minC1===null || cmp(margin,minC1)<0) minC1=margin;
    return;
  }
  if (token==="2") {
    counts.C2++;
    if (!c2Pass(box)) failures.push("C2 leaf "+cursor);
    return;
  }
  if (token==="U") {
    counts.U++;
    const lb=objectiveLower(box);
    if (lb*Ucert.d<Ucert.n*SCALE) failures.push("U leaf "+cursor);
    if (minU===null || lb<minU) minU=lb;
    return;
  }
  if (token==="P") {
    counts.P++;
    const lb=objectiveLower(box);
    if (lb*Lnew.d<Lnew.n*SCALE) failures.push("P leaf "+cursor);
    if (minP===null || lb<minP) minP=lb;
    return;
  }
  throw new Error("Unknown token "+token);
}
walk(root,0);
const expected={X:7883,T:11150,C1:6162,C2:3,U:392,P:12477};
for (const k of Object.keys(expected))
  if (counts[k]!==expected[k]) failures.push("count "+k);
if (cursor!==tree.length) failures.push("unconsumed tree suffix");
if (!convexThresholdPass) failures.push("convexity threshold 1.04>3/2 ln(2)");
if (!gapPass) failures.push("final gap");
if (!targetPass) failures.push("Lnew does not exceed 73/40000");

const report={
  verifier:"exact BigInt fixed-point rational interval verifier",
  status:failures.length?"FAIL":"PASS",
  parameters:{d:4,kappa:1},
  result:{L_new:"913/500000",target:"73/40000",U_cert:String(Ucert.n)+"/"+String(Ucert.d),gap:String(gap.n)+"/"+String(gap.d),gap_below_1_over_1000:gapPass},
  tree:{characters:tree.length,consumed:cursor,counts,max_depth:maxDepth,terminal_leaves:counts.C1+counts.C2+counts.U+counts.P,split_nodes:counts.X+counts.T},
  convexity:{threshold:"1.04",three_halves_ln2_upper_below_1_04:convexThresholdPass},
  minima:{P_leaf_lower_minimum:minP===null?null:fixedString(minP),U_leaf_lower_minimum:minU===null?null:fixedString(minU),C1_margin_minimum:minC1===null?null:String(minC1.n)+"/"+String(minC1.d)},
  exact_midpoint_partition_induction:cursor===tree.length,
  cached:{log:logCache.size,entropy:hCache.size,f4:f4Cache.size},
  failures
};
console.log(JSON.stringify(report,null,2));
if (failures.length) process.exit(1);
