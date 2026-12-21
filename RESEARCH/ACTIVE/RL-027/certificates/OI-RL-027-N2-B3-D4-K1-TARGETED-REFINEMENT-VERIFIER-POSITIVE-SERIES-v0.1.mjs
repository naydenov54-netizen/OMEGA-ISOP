#!/usr/bin/env node
// OMEGA-ISOP / RL-027 / N2-B.3 / d=4, kappa=1
// Independent exact fixed-point interval verifier using the positive log series.
// Usage: node verifier-positive-series.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt REFINEMENT_TREE.txt
// No external packages. All interval rounding is directed integer arithmetic.

import fs from "node:fs";
const [primaryPath, gridPath, treePath] = process.argv.slice(2);
if (!primaryPath || !gridPath || !treePath) {
  console.error("Usage: node verifier-positive-series.mjs PRIMARY_CHECKPOINT.txt F3_GRID_v0.4.txt REFINEMENT_TREE.txt");
  process.exit(2);
}
const primary=fs.readFileSync(primaryPath,"utf8");
const gridText=fs.readFileSync(gridPath,"utf8");
const treeFile=fs.readFileSync(treePath,"utf8");

function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a||1n;}
function Q(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return{n:n/g,d:d/g};}
const add=(a,b)=>Q(a.n*b.d+b.n*a.d,a.d*b.d);
const sub=(a,b)=>Q(a.n*b.d-b.n*a.d,a.d*b.d);
const mul=(a,b)=>Q(a.n*b.n,a.d*b.d);
const div=(a,b)=>Q(a.n*b.d,a.d*b.n);
const cmp=(a,b)=>{const z=a.n*b.d-b.n*a.d;return z<0n?-1:z>0n?1:0;};
function parseQ(s){s=String(s).trim();if(s.includes("/")){const p=s.split("/");return Q(p[0],p[1]);}if(s.includes(".")){const p=s.split(".");return Q(BigInt(p[0]+p[1]),10n**BigInt(p[1].length));}return Q(s);}
function mustMatch(re,txt,label){const m=txt.match(re);if(!m)throw Error("Cannot parse "+label);return m;}
function parseAfter(label,txt){return parseQ(mustMatch(new RegExp(label+"\\s*=\\s*([0-9]+\\s*/\\s*[0-9]+)"),txt,label)[1].replace(/\s/g,""));}

const SCALE=10n**30n,NLOG=100n;
const floorDiv=(a,b)=>{let q=a/b,r=a%b;if(r<0n)q--;return q;};
const ceilDiv=(a,b)=>-floorDiv(-a,b);
const qFloor=q=>floorDiv(q.n*SCALE,q.d);
const qCeil=q=>ceilDiv(q.n*SCALE,q.d);

// Independent positive-series enclosure. For 1<=m<2, z=(m-1)/m:
// ln(m)=sum_{k=1}^N z^k/k+R_N,
// 0<=R_N<=z^(N+1)/((N+1)*(1-z)).
// Every term is rounded outward at integer scale SCALE.
function logSeries(mn,md){
  const p=mn-md,q=mn;
  if(p===0n)return[0n,0n];
  let pn=p,qn=q,lo=0n,hi=0n;
  for(let k=1n;k<=NLOG;k++){
    const fl=floorDiv(pn*SCALE,qn*k);
    lo+=fl;hi+=fl+1n;
    pn*=p;qn*=q;
  }
  const tailNum=p**(NLOG+1n)*SCALE;
  const tailDen=(NLOG+1n)*q**NLOG*(q-p);
  return[lo,hi+ceilDiv(tailNum,tailDen)];
}
const ln2Int=logSeries(2n,1n);
const logCache=new Map(),hCache=new Map(),f4Cache=new Map();
function lnQ(x){
  const key=x.n+"/"+x.d;
  if(logCache.has(key))return logCache.get(key);
  if(x.n<=0n)throw Error("logarithm of nonpositive rational");
  let n=x.n,d=x.d,k=0n;
  while(n<d){n*=2n;k--;}
  while(n>=2n*d){d*=2n;k++;}
  const [a,b]=logSeries(n,d);
  let lo=a,hi=b;
  if(k>=0n){lo+=k*ln2Int[0];hi+=k*ln2Int[1];}
  else{lo+=k*ln2Int[1];hi+=k*ln2Int[0];}
  const out=[lo,hi];logCache.set(key,out);return out;
}
const ratMulIntInterval=(r,I)=>[floorDiv(r.n*I[0],r.d),ceilDiv(r.n*I[1],r.d)];
const half=Q(1,2),ln3I=lnQ(Q(3));
function hPoint(x){
  const key=x.n+"/"+x.d;
  if(hCache.has(key))return hCache.get(key);
  const om=sub(Q(1),x),a=ratMulIntInterval(x,lnQ(x)),b=ratMulIntInterval(om,lnQ(om));
  const out=[-a[1]-b[1],-a[0]-b[0]];hCache.set(key,out);return out;
}
function hRange(a,b){
  const x=hPoint(a),y=hPoint(b);
  let lo=x[0]<y[0]?x[0]:y[0],hi=x[1]>y[1]?x[1]:y[1];
  if(cmp(a,half)<=0&&cmp(half,b)<=0){const hm=hPoint(half)[1];if(hm>hi)hi=hm;}
  return[lo,hi];
}
function f4Point(x){
  const key=x.n+"/"+x.d;
  if(f4Cache.has(key))return f4Cache.get(key);
  const h=hPoint(x),z=ratMulIntInterval(sub(Q(1),x),ln3I),out=[h[0]+z[0],h[1]+z[1]];
  f4Cache.set(key,out);return out;
}
function f4Range(a,b){return[f4Point(b)[0],f4Point(a)[1]];}
function divIntInterval(num,denLo,denHi){
  if(cmp(denLo,Q(0))<=0)throw Error("nonpositive denominator lower endpoint");
  const pairs=[[num[0],denLo],[num[0],denHi],[num[1],denLo],[num[1],denHi]];
  let lo=null,hi=null;
  for(const [v,d] of pairs){const a=floorDiv(v*d.d,d.n),b=ceilDiv(v*d.d,d.n);lo=lo===null||a<lo?a:lo;hi=hi===null||b>hi?b:hi;}
  return[lo,hi];
}
const p3=u=>{const z=sub(Q(1),u);return add(mul(u,u),div(mul(z,z),Q(2)));};
const p4=x=>{const z=sub(Q(1),x);return add(mul(x,x),div(mul(z,z),Q(3)));};

const rows=gridText.split(/\r?\n/).filter(s=>/^\d+\|/.test(s)).map(s=>s.split("|"));
if(rows.length!==220)throw Error("Expected 220 F3 grid rows");
const grid=rows.map(f=>({j:Number(f[0]),q:parseQ(f[1]),uhi:parseQ(f[3])}));
for(let j=0;j<220;j++)if(grid[j].j!==j||cmp(grid[j].q,Q(BigInt(j),200n))!==0)throw Error("F3 grid index mismatch "+j);

// F3 convexity on s>=3/2 ln(2):
// F3''=[3L-(3u-1)/(u(1-u))]/L^3.
// g(u)=3u(1-u)L-(3u-1), g(1/3)=0,
// g'(u)=3(1-2u)L>=0 for 1/3<=u<=1/2.
const convexThresholdPass=75n*ln2Int[1]<52n*SCALE;
function f3Upper(vlo){
  let j=Number(floorDiv(200n*vlo,SCALE));if(j<0)j=0;if(j>219)j=219;
  const y0=p3(grid[j].uhi);
  if(j<208||j===219)return qCeil(y0);
  const y1=p3(grid[j+1].uhi),alpha=200n*vlo-BigInt(j)*SCALE;
  if(alpha<0n||alpha>SCALE)throw Error("secant interpolation parameter outside [0,1]");
  return qCeil(add(mul(y0,Q(SCALE-alpha,SCALE)),mul(y1,Q(alpha,SCALE))));
}
function residualInterval(box){
  const fr=f4Range(box.xa,box.xb),hr=hRange(box.ta,box.tb);
  return divIntInterval([fr[0]-hr[1],fr[1]-hr[0]],sub(Q(1),box.tb),sub(Q(1),box.ta));
}
function objectiveLower(box){
  const v=residualInterval(box),vlo=v[0]<0n?0n:v[0],vhi=v[1]>ln3I[1]?ln3I[1]:v[1];
  if(v[1]<0n||v[0]>ln3I[1]||vlo>vhi)throw Error("Objective witness has empty residual-feasible intersection");
  const f3hi=f3Upper(vlo),p4lo=qFloor(p4(box.xa)),tb2hi=qCeil(mul(box.tb,box.tb));
  const om=sub(Q(1),box.ta),om2=mul(om,om),productHi=ceilDiv(om2.n*f3hi,om2.d);
  return p4lo-tb2hi-productHi;
}
function c2Pass(box){return hRange(box.ta,box.tb)[0]-f4Range(box.xa,box.xb)[1]>0n;}
function fixedString(x){const whole=x/SCALE,rem=x%SCALE;return String(whole)+"."+String(rem<0n?-rem:rem).toString().padStart(30,"0").slice(0,20);}

const rootMatch=mustMatch(/x in \[\s*([0-9]+)\s*\/\s*([0-9]+),\s*([0-9]+)\s*\/\s*([0-9]+)\s*\]\s*t in \[\s*([0-9]+)\s*\/\s*([0-9]+),\s*([0-9]+)\s*\/\s*([0-9]+)\s*\]/,primary,"outer rectangle");
const root={xa:Q(rootMatch[1],rootMatch[2]),xb:Q(rootMatch[3],rootMatch[4]),ta:Q(rootMatch[5],rootMatch[6]),tb:Q(rootMatch[7],rootMatch[8])};
const r0=parseAfter("r0_lower",primary),Ucert=parseAfter("U_cert",primary),Lnew=Q(913,500000),claim=Q(73,40000),gap=sub(Ucert,Lnew);
const treeMatch=mustMatch(/TREE_CODE_BEGIN\n([X T12URP]+)\nTREE_CODE_END/,treeFile,"refinement tree"),tree=treeMatch[1].replace(/\s/g,"");
const counts={X:0,T:0,C1:0,C2:0,U:0,P:0},failures=[];
let cursor=0,maxDepth=0,minP=null,minU=null,minC1=null;
function walk(box,depth){
  if(cursor>=tree.length)throw Error("Truncated tree");
  const token=tree[cursor++];maxDepth=Math.max(maxDepth,depth);
  if(token==="X"){counts.X++;const mid=div(add(box.xa,box.xb),Q(2));walk({...box,xb:mid},depth+1);walk({...box,xa:mid},depth+1);return;}
  if(token==="T"){counts.T++;const mid=div(add(box.ta,box.tb),Q(2));walk({...box,tb:mid},depth+1);walk({...box,ta:mid},depth+1);return;}
  if(token==="1"){counts.C1++;const m=add(sub(box.ta,box.xb),r0);if(cmp(m,Q(0))<=0)failures.push("C1");if(minC1===null||cmp(m,minC1)<0)minC1=m;return;}
  if(token==="2"){counts.C2++;if(!c2Pass(box))failures.push("C2");return;}
  if(token==="U"){counts.U++;const v=objectiveLower(box);if(v*Ucert.d<Ucert.n*SCALE)failures.push("U");if(minU===null||v<minU)minU=v;return;}
  if(token==="P"){counts.P++;const v=objectiveLower(box);if(v*Lnew.d<Lnew.n*SCALE)failures.push("P");if(minP===null||v<minP)minP=v;return;}
  throw Error("Unknown token "+token);
}
walk(root,0);
const expected={X:7883,T:11150,C1:6162,C2:3,U:392,P:12477};
for(const k of Object.keys(expected))if(counts[k]!==expected[k])failures.push("count "+k);
if(cursor!==tree.length)failures.push("unconsumed suffix");
if(!convexThresholdPass)failures.push("convexity threshold");
if(cmp(gap,Q(0))<=0||cmp(gap,Q(1,1000))>=0)failures.push("final gap");
if(cmp(Lnew,claim)<=0)failures.push("target comparison");
const report={
  verifier:"independent positive-series fixed-point rational interval verifier",
  status:failures.length?"FAIL":"PASS",
  parameters:{d:4,kappa:1},
  result:{L_new:"913/500000",claim:"73/40000",U_cert:String(Ucert.n)+"/"+String(Ucert.d),gap:String(gap.n)+"/"+String(gap.d)},
  tree:{characters:tree.length,consumed:cursor,counts,max_depth:maxDepth,split_nodes:counts.X+counts.T,terminal_leaves:counts.C1+counts.C2+counts.U+counts.P},
  convexity_threshold_pass:convexThresholdPass,
  minima:{P_leaf_lower_minimum:minP===null?null:fixedString(minP),U_leaf_lower_minimum:minU===null?null:fixedString(minU),C1_margin_minimum:minC1===null?null:String(minC1.n)+"/"+String(minC1.d)},
  exact_midpoint_partition_induction:cursor===tree.length,
  cached:{log:logCache.size,entropy:hCache.size,f4:f4Cache.size},
  failures
};
console.log(JSON.stringify(report,null,2));
if(failures.length)process.exit(1);
