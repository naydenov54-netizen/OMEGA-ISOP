import json, math, hashlib
from fractions import Fraction
from itertools import combinations, product
from collections import Counter
import numpy as np

CHECKER='OI-RL-027-D4-D6-136-ONE-ROW-OMISSION-CHECKER.py'
ARCHIVE='OI-RL-027-D4-D6-GREEDY-REDUCTION-FINAL-CERTIFICATES.json'
source=open(CHECKER,encoding='utf-8').read(); marker='import json,collections,hashlib,sys,os\n'; env={}
exec(compile(source.split(marker,1)[0],CHECKER,'exec'),env)
JSETS=env['JSETS']; candidates=env['candidates']; fm=env['fm']
archive=json.load(open(ARCHIVE))
meta=archive['metadata']; records=archive['certificates']
if meta['final_premise_rows'] != [654] or len(records)!=8800: raise SystemExit('metadata/record count failure')
# Reconstruct the 50 support-cell closures.
cells=[]
for state in product((0,1,2),repeat=4):
 X={i for i,s in enumerate(state) if s==1};Y={i for i,s in enumerate(state) if s==2}
 if X and Y:cells.append((X,Y))
if len(cells)!=50:raise SystemExit('support-cell count failure')

def lp(target_row,X,Y,choices):
 target=fm[target_row-1];groups=[j for j,a in enumerate(target[:14]) if a<0]
 if len(groups)!=len(choices):raise SystemExit('choice arity')
 selected={j:candidates[JSETS[j]][choice] for j,choice in zip(groups,choices)}
 n=26;c=np.zeros(n,dtype=np.int64)
 for j in groups:c[:12]-=(-target[j])*np.asarray(selected[j],dtype=np.int64)
 c[4:8]+=target[14]
 A=[];b=[]
 for i in range(3):
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[4+i+1],q[4+i]=1,-1,1,-1;A.append(q);b.append(0)
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[8+i+1],q[8+i]=1,-1,1,-1;A.append(q);b.append(0)
 for j,J in enumerate(JSETS):
  for f in candidates[J]:
   q=np.zeros(n,dtype=np.int64);q[:12]=f;q[12+j]=-1;A.append(q);b.append(0)
 rr=fm[653];q=np.zeros(n,dtype=np.int64);q[4:8]=-rr[14];q[12:26]=-np.asarray(rr[:14],dtype=np.int64);A.append(q);b.append(0)
 Ae=np.zeros((2,n),dtype=np.int64);Ae[0,:4]=1;Ae[0,4:8]=1;Ae[1,:4]=1;Ae[1,8:12]=1;be=np.array([1,1],dtype=np.int64)
 bounds=[(0,1)]*4+[(0,1) if i in X else (0,0) for i in range(4)]+[(0,1) if i in Y else (0,0) for i in range(4)]+[(-1,1)]*14
 return c,np.asarray(A,dtype=np.int64),np.asarray(b,dtype=np.int64),Ae,be,bounds

def verify(c,A,b,Ae,be,bounds,du):
 def get(items,size,sign):
  out={};last=-1
  for pair in items:
   i,s=pair
   if type(i) is not int or i<=last or i<0 or i>=size:raise SystemExit('sparse index/order failure')
   last=i;v=Fraction(s)
   if v==0:raise SystemExit('zero sparse multiplier')
   if sign=='nonpos' and v>0:raise SystemExit('inequality dual sign')
   if sign=='nonneg' and v<0:raise SystemExit('bound dual sign')
   out[i]=v
  return out
 yu=get(du['inequality'],len(A),'nonpos');ye=get(du['equality'],len(Ae),'free');yl=get(du['lower_bounds'],len(c),'nonneg');yh=get(du['upper_bounds'],len(c),'nonpos')
 for j in range(len(c)):
  v=sum((Fraction(int(A[i,j]))*a for i,a in yu.items()),Fraction(0))+sum((Fraction(int(Ae[i,j]))*a for i,a in ye.items()),Fraction(0))+yl.get(j,Fraction(0))+yh.get(j,Fraction(0))
  if v!=Fraction(int(c[j])):return False
 obj=sum((Fraction(int(b[i]))*a for i,a in yu.items()),Fraction(0))+sum((Fraction(int(be[i]))*a for i,a in ye.items()),Fraction(0))+sum((Fraction(bounds[j][0])*a for j,a in yl.items()),Fraction(0))+sum((Fraction(bounds[j][1])*a for j,a in yh.items()),Fraction(0))
 return obj==0 and Fraction(du['dual_objective'])==0

expected=set()
for target in [1,2,3,4,5,8,10]:
 groups=[j for j,a in enumerate(fm[target-1][:14]) if a<0]
 for cid in range(50):
  for choices in product(*[range(len(candidates[JSETS[j]])) for j in groups]):
   expected.add((target,cid,tuple(choices)))
seen=set();maxden=1;maxsupport=0;byrow=Counter()
for rec in records:
 key=(rec['target_row'],rec['support_cell_id'],tuple(rec['candidate_choices_0based']))
 if key in seen:raise SystemExit('duplicate certificate case')
 seen.add(key)
 target,cid,choices=key;X,Y=cells[cid]
 if rec['support_X_0based']!=sorted(X) or rec['support_Y_0based']!=sorted(Y):raise SystemExit('support metadata mismatch')
 c,A,b,Ae,be,bounds=lp(target,X,Y,choices)
 if not verify(c,A,b,Ae,be,bounds,rec['dual']):raise SystemExit('exact certificate failure '+str(key))
 vals=[Fraction(v) for group in ('inequality','equality','lower_bounds','upper_bounds') for _,v in rec['dual'][group]]
 maxden=max(maxden,max((v.denominator for v in vals),default=1));maxsupport=max(maxsupport,len(vals));byrow[target]+=1
if seen!=expected:raise SystemExit(f'coverage mismatch missing={len(expected-seen)} extra={len(seen-expected)}')
# Verify the row-654 necessity counterexample with no premise inequalities.
w=[Fraction(s) for s in meta['row_654_necessity_witness']['primal_variables_exact']]
X,Y=cells[21];c,A,b,Ae,be,bounds=lp(1,X,Y,(0,3))
# Remove the sole row-654 inequality, leaving only domain and envelope constraints.
A0=A[:-1];b0=b[:-1]
feas=all(sum((Fraction(int(A0[i,j]))*w[j] for j in range(len(c))),Fraction(0))<=Fraction(int(b0[i])) for i in range(len(A0)))
feas=feas and all(sum((Fraction(int(Ae[i,j]))*w[j] for j in range(len(c))),Fraction(0))==Fraction(int(be[i])) for i in range(len(Ae)))
feas=feas and all(Fraction(lo)<=w[j]<=Fraction(hi) for j,(lo,hi) in enumerate(bounds))
obj=sum((Fraction(int(c[j]))*w[j] for j in range(len(c))),Fraction(0))
if not feas or obj!=Fraction(-1,15):raise SystemExit(('necessity witness failed',feas,obj))
print('FINAL_PREMISE_SET: {654}')
print('ROW_654_COEFFICIENT_VECTOR:',fm[653])
print('CERTIFICATE_COVERAGE:',len(seen),'/',len(expected),'PASS')
print('EXACT_STATIONARITY: PASS')
print('EXACT_DUAL_OBJECTIVE_ZERO: PASS')
print('MAX_DENOMINATOR:',maxden,'MAX_DUAL_SUPPORT:',maxsupport)
print('PER_TARGET_ROW:',dict(sorted(byrow.items())))
print('ROW_654_COUNTEREXAMPLE_WITH_ZERO_PREMISES: PASS')
print('COUNTEREXAMPLE_OBJECTIVE:',obj)
print('GLOBAL_MINIMUM_CARDINALITY: 1 (empty premise set refuted; singleton {654} sufficient)')
print('ARCHIVE_SHA256:',hashlib.sha256(open(ARCHIVE,'rb').read()).hexdigest())
print('RESULT: PASS')
