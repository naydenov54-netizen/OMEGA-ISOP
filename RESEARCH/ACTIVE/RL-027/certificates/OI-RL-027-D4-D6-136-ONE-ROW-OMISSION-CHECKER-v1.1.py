# v1.1 HARDENED: all verification checks remain active under Python -O and -OO.
from itertools import combinations, product
from collections import Counter
import math
def need(condition, message):
 if not condition:
  raise AssertionError(message)

JSETS=[(1,),(2,),(3,),(4,),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4),(1,2,3),(1,2,4),(1,3,4),(2,3,4)]
def normalize(v):
 g=0
 for q in v:g=math.gcd(g,abs(int(q)))
 return tuple(int(q)//g for q in v) if g else tuple(int(q) for q in v)
def partition_from_subset(S,r):
 vals=[S[-1]-r]+[S[k]-(k+1) for k in range(r-2,-1,-1)]
 return tuple(v for v in vals if v>0)
def lr_coefficient(lam,mu,nu):
 if len(lam)>len(nu):return 0
 if any((lam[i] if i<len(lam) else 0)>nu[i] for i in range(len(nu))):return 0
 cells=[]
 for i,nrow in enumerate(nu):
  inner=lam[i] if i<len(lam) else 0
  for col in range(inner+1,nrow+1):cells.append((i,col))
 if len(cells)!=sum(mu):return 0
 cells.sort(key=lambda q:(q[0],-q[1])); counts=[0]*len(mu); assignment={}; total=0
 def visit(pos):
  nonlocal total
  if pos==len(cells):
   if counts==list(mu):total+=1
   return
  row,col=cells[pos]; right=assignment.get((row,col+1)); above=assignment.get((row-1,col))
  for value in range(1,len(mu)+1):
   if counts[value-1]>=mu[value-1]:continue
   if right is not None and value>right:continue
   if above is not None and above>=value:continue
   counts[value-1]+=1
   if all(counts[j]>=counts[j+1] for j in range(len(mu)-1)):
    assignment[(row,col)]=value;visit(pos+1);del assignment[(row,col)]
   counts[value-1]-=1
 visit(0);return total
triples=[]
for r in (1,2,3):
 for I in combinations(range(1,5),r):
  for J in combinations(range(1,5),r):
   for K in combinations(range(1,5),r):
    if lr_coefficient(partition_from_subset(I,r),partition_from_subset(J,r),partition_from_subset(K,r))>0:triples.append((I,J,K))
need(len(triples)==41, "verification failed at line 42")
candidates={J:[] for J in JSETS}
for I,J,K in triples:
 for block in (4,8):
  f=[0]*12
  for k in K:f[k-1]+=1;f[block+k-1]+=1
  for i in I:f[i-1]-=1
  candidates[J].append(tuple(f))
N=19;initial=[]
for j,J in enumerate(JSETS):
 v=[0]*N
 for k in J:v[k-1]=1
 v[4+j]=-1;initial.append(normalize(v))
for a,b in ((1,2),(2,3),(3,4)):
 v=[0]*N;v[a-1],v[b-1]=1,-1;initial.append(normalize(v))
v=[0]*N
for k in range(4):v[k]=1
v[-1]=-1;initial.extend((normalize(v),normalize([-q for q in v])))
v=[0]*N;v[3]=1;initial.append(normalize(v))
rows=list(dict.fromkeys(initial)); need(len(rows)==20, "verification failed at line 61")
for col in (0,1,3,2):
 P=[r for r in rows if r[col]>0]; M=[r for r in rows if r[col]<0]; Z=[r for r in rows if r[col]==0]
 out=list(Z)
 for p in P:
  for q in M:out.append(normalize([(-q[col])*p[k]+p[col]*q[k] for k in range(N)]))
 rows=list(dict.fromkeys(out))
fm=[r[4:] for r in rows if any(r)];need(len(fm)==1533, "verification failed at line 68")
facet=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,18,20,21,23,24,25,27,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,63,69,70,73,77,78,87,88,91,92,100,115,140,142,143,147,151,155,181,189,190,191,192,193,194,195,196,197,198,199,242,246,250,294,299,301,304,347,348,349,350,351,357,358,399,400,401,402,403,410,411,419,434,452,453,503,505,512,550,597,604,645,646,647,648,649,653,654,655,656,657,658,693,699,703,739,747,749,752,787,789,791,806,909,910,912,939,1026,1029,1068,1072,1281,1324,1325,1358,1374,1502,1533]

import json,collections,hashlib,sys,os
from fractions import Fraction
import numpy as np
SRC=sys.argv[1] if len(sys.argv)>1 else 'OI-RL-027-S8.12-D4-D6-EXACT-CERTIFICATES.json'
REP=sys.argv[2] if len(sys.argv)>2 else 'OI-RL-027-D4-D6-136-ONE-ROW-OMISSION-REPLACEMENT-CERTIFICATES.json'
d=json.load(open(SRC));rep=json.load(open(REP))
all_premise_rows=d['conventions']['premise_rows'];removed=(23,658)
premise_rows=[x for x in all_premise_rows if x['row'] not in removed]
need(len(premise_rows)==136, "verification failed at line 79")
facet=[x['row'] for x in premise_rows]
targets=[1,2,3,4,5,8,10]
cells=[]
for state in product((0,1,2),repeat=4):
 X={i for i,s in enumerate(state) if s==1};Y={i for i,s in enumerate(state) if s==2}
 if X and Y:cells.append((X,Y))
need(len(cells)==50, "verification failed at line 86")

srcsha=hashlib.sha256(open(SRC,'rb').read()).hexdigest()
need(rep['metadata']['original_d6_archive_sha256']==srcsha, "verification failed at line 89")
need(rep['metadata']['baseline_premise_count']==136, "verification failed at line 90")
need(rep['metadata']['premise_rows_removed_from_138']==[23,658], "verification failed at line 91")

# Determine the exact replacement-case coverage required by the original certificate archive.
records_by_row=collections.defaultdict(list)
for rec in d['certificates']:
 used={idx-88 for idx,mul in rec['dual']['inequality'] if idx>=88}
 for pos in used:records_by_row[all_premise_rows[pos]['row']].append(rec)
need(not records_by_row[23] and not records_by_row[658], "verification failed at line 98")
expected=set()
for omit in facet:
 for rec in records_by_row.get(omit,[]):
  expected.add((omit,rec['target_row'],rec['support_cell_id'],tuple(rec['candidate_choices_0based'])))


def build_lp(row_index,X,Y,selected,omit_row):
 target=fm[row_index];groups=[j for j,a in enumerate(target[:14]) if a<0]
 n=26;objective=np.zeros(n,dtype=np.int64)
 for j in groups:objective[:12]-=(-target[j])*np.asarray(selected[j],dtype=np.int64)
 objective[4:8]+=target[14]
 Aub=[];bub=[]
 for i in range(3):
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[4+i+1],q[4+i]=1,-1,1,-1;Aub.append(q);bub.append(0)
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[8+i+1],q[8+i]=1,-1,1,-1;Aub.append(q);bub.append(0)
 for j,J in enumerate(JSETS):
  for f in candidates[J]:
   q=np.zeros(n,dtype=np.int64);q[:12]=f;q[12+j]=-1;Aub.append(q);bub.append(0)
 for rr in premise_rows:
  if rr['row']==omit_row:continue
  r=fm[rr['row']-1];q=np.zeros(n,dtype=np.int64);q[4:8]=-r[14];q[12:26]=-np.asarray(r[:14],dtype=np.int64);Aub.append(q);bub.append(0)
 Aeq=np.zeros((2,n),dtype=np.int64);Aeq[0,:4]=1;Aeq[0,4:8]=1;Aeq[1,:4]=1;Aeq[1,8:12]=1;beq=np.array([1,1],dtype=np.int64)
 bounds=[(0,1)]*4+[(0,1) if i in X else (0,0) for i in range(4)]+[(0,1) if i in Y else (0,0) for i in range(4)]+[(-1,1)]*14
 return objective,np.asarray(Aub,dtype=np.int64),np.asarray(bub,dtype=np.int64),Aeq,beq,bounds

def parse_list(items,size,name,sign):
 need(isinstance(items,list), name)
 out={};prev=-1
 for pair in items:
  need(isinstance(pair,list) and len(pair)==2, "verification failed at line 128")
  i,s=pair
  need(type(i) is int and 0<=i<size and i>prev and i not in out, "verification failed at line 130")
  prev=i;v=Fraction(s);need(v!=0, "verification failed at line 131")
  if sign=='nonpos':need(v<=0, "verification failed at line 132")
  if sign=='nonneg':need(v>=0, "verification failed at line 133")
  out[i]=v
 return out

seen=set();maxden=1;maxsupport=0;byomit=collections.Counter()
for nrec,rec in enumerate(rep['certificates']):
 omit=rec['omitted_premise_row'];rownum=rec['target_row'];cid=rec['support_cell_id'];choices=tuple(rec['candidate_choices_0based'])
 key=(omit,rownum,cid,choices)
 need(key in expected and key not in seen, ('coverage/duplicate',key))
 seen.add(key)
 need(rownum in targets and omit in facet, "verification failed at line 143")
 X,Y=cells[cid]
 need(rec['support_X_0based']==sorted(X) and rec['support_Y_0based']==sorted(Y), "verification failed at line 145")
 r=fm[rownum-1];groups=[j for j,a in enumerate(r[:14]) if a<0]
 need(len(choices)==len(groups), "verification failed at line 147")
 selected={j:candidates[JSETS[j]][choice] for j,choice in zip(groups,choices)}
 c,A,b,Ae,be,bounds=build_lp(rownum-1,X,Y,selected,omit)
 du=rec['dual']
 yu=parse_list(du['inequality'],len(A),'inequality','nonpos')
 ye=parse_list(du['equality'],len(Ae),'equality','free')
 yl=parse_list(du['lower_bounds'],len(c),'lower_bounds','nonneg')
 yh=parse_list(du['upper_bounds'],len(c),'upper_bounds','nonpos')
 lhs=[Fraction(0) for _ in c]
 for i,v in yu.items():
  for j,a in enumerate(A[i]):
   if a:lhs[j]+=Fraction(int(a))*v
 for i,v in ye.items():
  for j,a in enumerate(Ae[i]):
   if a:lhs[j]+=Fraction(int(a))*v
 for j,v in yl.items():lhs[j]+=v
 for j,v in yh.items():lhs[j]+=v
 need(all(lhs[j]==Fraction(int(c[j])) for j in range(len(c))), ('stationarity',key))
 val=sum((Fraction(int(b[i]))*v for i,v in yu.items()),Fraction(0))
 val+=sum((Fraction(int(be[i]))*v for i,v in ye.items()),Fraction(0))
 val+=sum((Fraction(bounds[j][0])*v for j,v in yl.items()),Fraction(0))
 val+=sum((Fraction(bounds[j][1])*v for j,v in yh.items()),Fraction(0))
 need(val==0 and Fraction(du['dual_objective'])==0, ('dual objective',key,val))
 allm=list(yu.values())+list(ye.values())+list(yl.values())+list(yh.values())
 maxden=max(maxden,max((v.denominator for v in allm),default=1));maxsupport=max(maxsupport,len(allm));byomit[omit]+=1
need(seen==expected, ('missing cases',len(expected-seen),'extra',len(seen-expected)))
need(len(seen)==19192, "verification failed at line 173")
need(len(rep['certificates'])==rep['metadata']['replacement_certificate_count'], "verification failed at line 174")
print('ORIGINAL_D6_ARCHIVE_SHA256:',srcsha)
print('BASELINE_PREMISES:',len(premise_rows),'REMOVED_ROWS:',removed)
print('ONE-ROW_OMISSION_TESTS:',len(premise_rows))
print('REPLACEMENT_CERTIFICATES:',len(seen),'EXPECTED:',len(expected))
print('COVERAGE: PASS')
print('EXACT_STATIONARITY: PASS')
print('EXACT_DUAL_OBJECTIVE_ZERO: PASS')
print('MAX_DENOMINATOR:',maxden,'MAX_DUAL_SUPPORT:',maxsupport)
print('PER_OMISSION_COUNTS:',dict(sorted(byomit.items())))
print('REPLACEMENT_JSON_BYTES:',os.path.getsize(REP))
print('REPLACEMENT_JSON_SHA256:',hashlib.sha256(open(REP,'rb').read()).hexdigest())
print('RESULT: ALL 136 PREMISES ARE INDIVIDUALLY REDUNDANT FOR THE SEVEN D6 IMPLICATIONS RELATIVE TO THE OTHER 135.')
print('LIMIT: THIS DOES NOT ESTABLISH THAT ALL 136 CAN BE DELETED SIMULTANEOUSLY OR DETERMINE A MINIMUM PREMISE SUBSET.')
