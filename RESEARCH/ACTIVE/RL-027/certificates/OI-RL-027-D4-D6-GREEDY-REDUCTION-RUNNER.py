import json, math, hashlib, sys, os, time, pickle
from fractions import Fraction
from itertools import product
from collections import defaultdict, Counter
import numpy as np
from scipy.optimize import linprog

CHECKER='OI-RL-027-D4-D6-136-ONE-ROW-OMISSION-CHECKER.py'
ORIG='OI-RL-027-S8.12-D4-D6-EXACT-CERTIFICATES.json'
# Execute only the deterministic exact FM/Horn reconstruction prefix from the audited checker.
src=open(CHECKER,encoding='utf-8').read()
marker='import json,collections,hashlib,sys,os\n'
if marker not in src: raise RuntimeError('checker prefix marker missing')
ns={}
exec(compile(src.split(marker,1)[0],CHECKER,'exec'),ns)
JSETS=ns['JSETS']; candidates=ns['candidates']; fm=ns['fm']; normalize=ns['normalize']
# The 136 baseline rows are precisely the original 138 rows excluding 23 and 658.
d=json.load(open(ORIG,encoding='utf-8'))
orig_rows=d['conventions']['premise_rows']
removed={23,658}
base_rows=[x for x in orig_rows if x['row'] not in removed]
if len(base_rows)!=136: raise RuntimeError('baseline row count mismatch')
row_to_pos={x['row']:i for i,x in enumerate(base_rows)}
row_numbers=[x['row'] for x in base_rows]
if row_numbers != sorted(row_numbers): raise RuntimeError('baseline row order not ascending')
TARGETS=[1,2,3,4,5,8,10]
# Build all 50 support-cell closures in the exact deterministic order.
cells=[]
for state in product((0,1,2),repeat=4):
 X={i for i,s in enumerate(state) if s==1}; Y={i for i,s in enumerate(state) if s==2}
 if X and Y: cells.append((X,Y))
if len(cells)!=50: raise RuntimeError('support-cell count mismatch')

# Fixed-slot LP construction: all 136 premise slots remain in place. A deleted
# premise is represented by 0 <= 0, preserving every other dual row index.
def build_lp(row_number, X, Y, choices, active_rows):
 target=fm[row_number-1]
 groups=[j for j,a in enumerate(target[:14]) if a<0]
 if len(groups)!=len(choices): raise RuntimeError('candidate choice arity mismatch')
 selected={j:candidates[JSETS[j]][choice] for j,choice in zip(groups,choices)}
 n=26; c=np.zeros(n,dtype=np.int64)
 for j in groups: c[:12]-=(-target[j])*np.asarray(selected[j],dtype=np.int64)
 c[4:8]+=target[14]
 Aub=[]; bub=[]
 for i in range(3):
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[4+i+1],q[4+i]=1,-1,1,-1;Aub.append(q);bub.append(0)
  q=np.zeros(n,dtype=np.int64);q[i+1],q[i],q[8+i+1],q[8+i]=1,-1,1,-1;Aub.append(q);bub.append(0)
 for j,J in enumerate(JSETS):
  for f in candidates[J]:
   q=np.zeros(n,dtype=np.int64);q[:12]=f;q[12+j]=-1;Aub.append(q);bub.append(0)
 for pos,rr in enumerate(base_rows):
  if rr['row'] not in active_rows:
   Aub.append(np.zeros(n,dtype=np.int64));bub.append(0);continue
  r=fm[rr['row']-1];q=np.zeros(n,dtype=np.int64)
  q[4:8]=-r[14];q[12:26]=-np.asarray(r[:14],dtype=np.int64);Aub.append(q);bub.append(0)
 Ae=np.zeros((2,n),dtype=np.int64);Ae[0,:4]=1;Ae[0,4:8]=1;Ae[1,:4]=1;Ae[1,8:12]=1
 be=np.array([1,1],dtype=np.int64)
 bounds=[(0,1)]*4+[(0,1) if i in X else (0,0) for i in range(4)]+[(0,1) if i in Y else (0,0) for i in range(4)]+[(-1,1)]*14
 return c,np.asarray(Aub,dtype=np.int64),np.asarray(bub,dtype=np.int64),Ae,be,bounds

def verify_dual(c,A,b,Ae,be,bounds,du):
 def parse(items,size,sign):
  out={};prev=-1
  if not isinstance(items,list): return None
  for pair in items:
   if not isinstance(pair,list) or len(pair)!=2:return None
   i,s=pair
   if type(i) is not int or i<0 or i>=size or i<=prev:return None
   prev=i
   try:v=Fraction(s)
   except Exception:return None
   if v==0:return None
   if sign=='nonpos' and v>0:return None
   if sign=='nonneg' and v<0:return None
   out[i]=v
  return out
 yu=parse(du.get('inequality'),len(A),'nonpos');ye=parse(du.get('equality'),len(Ae),'free')
 yl=parse(du.get('lower_bounds'),len(c),'nonneg');yh=parse(du.get('upper_bounds'),len(c),'nonpos')
 if any(x is None for x in (yu,ye,yl,yh)):return False
 for j in range(len(c)):
  lhs=sum((Fraction(int(A[i,j]))*v for i,v in yu.items()),Fraction(0))
  lhs+=sum((Fraction(int(Ae[i,j]))*v for i,v in ye.items()),Fraction(0))
  lhs+=yl.get(j,Fraction(0))+yh.get(j,Fraction(0))
  if lhs!=Fraction(int(c[j])):return False
 val=sum((Fraction(int(b[i]))*v for i,v in yu.items()),Fraction(0))
 val+=sum((Fraction(int(be[i]))*v for i,v in ye.items()),Fraction(0))
 val+=sum((Fraction(bounds[j][0])*v for j,v in yl.items()),Fraction(0))
 val+=sum((Fraction(bounds[j][1])*v for j,v in yh.items()),Fraction(0))
 return val==0 and Fraction(du.get('dual_objective','nan'))==0

def remap_original_dual(du):
 out={k:[list(p) for p in v] if isinstance(v,list) else v for k,v in du.items()}
 mapped=[]
 for idx,mul in out['inequality']:
  if idx<88: mapped.append([idx,mul]);continue
  oldpos=idx-88
  if oldpos>=len(orig_rows): raise RuntimeError('original dual index out of range')
  oldrow=orig_rows[oldpos]['row']
  if oldrow in removed:
   if Fraction(mul)!=0: raise RuntimeError('removed baseline row used in original cert')
   continue
  mapped.append([88+row_to_pos[oldrow],mul])
 out['inequality']=mapped
 return out

# Build 8800 current certificates with original-to-136 row-index remapping.
certs={}
for rec in d['certificates']:
 key=(rec['target_row'],rec['support_cell_id'],tuple(rec['candidate_choices_0based']))
 if key in certs: raise RuntimeError('duplicate original case')
 certs[key]={**rec,'dual':remap_original_dual(rec['dual'])}
if len(certs)!=8800: raise RuntimeError('original case count mismatch')
active=set(row_numbers)
# Verify all 8800 remapped certificates against the 136-row baseline before reduction.
for key,rec in certs.items():
 row,cid,choices=key;X,Y=cells[cid]
 if rec['support_X_0based']!=sorted(X) or rec['support_Y_0based']!=sorted(Y): raise RuntimeError('support-cell mismatch')
 c,A,b,Ae,be,bounds=build_lp(row,X,Y,choices,active)
 if not verify_dual(c,A,b,Ae,be,bounds,rec['dual']):
  raise RuntimeError('baseline remapped certificate failed: '+str(key))
print('BASELINE_REMAP_VALIDATION: PASS (8800/8800)',flush=True)

# Determine the row index represented by each sparse inequality multiplier.
def used_rows(du):
 return {row_numbers[idx-88] for idx,mul in du['inequality'] if idx>=88 and Fraction(mul)!=0}

history=[];total_solves=0;total_replacements=0;unresolved=[];necessary=[];completed_rows=[]
CKPT='RL027-D4-D6-GREEDY-REDUCTION-CHECKPOINT.pkl'
def save_ckpt():
 payload={'active_rows':sorted(active),'history':history,'total_solves':total_solves,'total_replacements':total_replacements,'unresolved':unresolved,'necessary':necessary,'completed_rows':completed_rows,'certificates':[{'target_row':k[0],'support_cell_id':k[1],'candidate_choices_0based':list(k[2]),'record':v} for k,v in certs.items()]}
 with open(CKPT+'.tmp','wb') as f: pickle.dump(payload,f,protocol=pickle.HIGHEST_PROTOCOL)
 os.replace(CKPT+'.tmp',CKPT)
if os.path.exists(CKPT):
 ck=pickle.load(open(CKPT,'rb'));active=set(ck['active_rows']);history=ck['history'];total_solves=ck['total_solves'];total_replacements=ck['total_replacements'];unresolved=ck['unresolved'];necessary=ck['necessary'];completed_rows=ck['completed_rows']
 certs={}
 for item in ck['certificates']:
  k=(item['target_row'],item['support_cell_id'],tuple(item['candidate_choices_0based']));certs[k]=item['record']
 print('RESUMED CHECKPOINT:',len(completed_rows),'rows complete; active=',len(active),flush=True)
for step,row_to_test in enumerate(row_numbers,1):
 if row_to_test in completed_rows: continue
 if row_to_test not in active:
  completed_rows.append(row_to_test);save_ckpt();continue
 affected=[key for key,rec in certs.items() if row_to_test in used_rows(rec['dual'])]
 print(f'[{step:03d}/136] TEST row={row_to_test} affected_cases={len(affected)} active={len(active)}',flush=True)
 if not affected:
  active.remove(row_to_test)
  history.append({'row':row_to_test,'decision':'REDUNDANT','affected_cases':0,'replacements':0})
  print('  REMOVE: no current certificate uses row',flush=True)
  completed_rows.append(row_to_test);save_ckpt()
  continue
 proposed={};failed=None;counterexample=None
 for n,key in enumerate(affected,1):
  rec=certs[key];target,cid,choices=key;X,Y=cells[cid]
  trial_active=active-{row_to_test}
  c,A,b,Ae,be,bounds=build_lp(target,X,Y,choices,trial_active)
  result=linprog(c,A_ub=A,b_ub=b,A_eq=Ae,b_eq=be,bounds=bounds,method='highs')
  total_solves+=1
  if not result.success:
   failed=('LP_NOT_OPTIMAL',key,result.status,result.message);break
  # Rationalize the solver's dual proposal and accept only exact certificates.
  yi=np.flatnonzero(np.abs(result.ineqlin.marginals)>1e-12)
  ei=np.flatnonzero(np.abs(result.eqlin.marginals)>1e-12)
  li=np.flatnonzero(np.abs(result.lower.marginals)>1e-12)
  ui=np.flatnonzero(np.abs(result.upper.marginals)>1e-12)
  yu={int(i):Fraction(float(result.ineqlin.marginals[i])).limit_denominator(10**8) for i in yi}
  ye={int(i):Fraction(float(result.eqlin.marginals[i])).limit_denominator(10**8) for i in ei}
  yl={int(i):Fraction(float(result.lower.marginals[i])).limit_denominator(10**8) for i in li}
  yh={int(i):Fraction(float(result.upper.marginals[i])).limit_denominator(10**8) for i in ui}
  du={'inequality':[[i,str(v)] for i,v in sorted(yu.items())],
      'equality':[[i,str(v)] for i,v in sorted(ye.items())],
      'lower_bounds':[[i,str(v)] for i,v in sorted(yl.items())],
      'upper_bounds':[[i,str(v)] for i,v in sorted(yh.items())],
      'dual_objective':'0'}
  # Calculate exact dual objective from the proposed rational multipliers.
  val=sum((Fraction(int(b[i]))*v for i,v in yu.items()),Fraction(0))
  val+=sum((Fraction(int(be[i]))*v for i,v in ye.items()),Fraction(0))
  val+=sum((Fraction(bounds[j][0])*v for j,v in yl.items()),Fraction(0))
  val+=sum((Fraction(bounds[j][1])*v for j,v in yh.items()),Fraction(0))
  du['dual_objective']=str(val)
  if verify_dual(c,A,b,Ae,be,bounds,du):
   proposed[key]={**rec,'dual':du}
  else:
   # If exact dual proposal fails, attempt exact rational primal witness.
   x=[Fraction(float(v)).limit_denominator(10**8) for v in result.x]
   feasible=all(sum((Fraction(int(A[i,j]))*x[j] for j in range(len(c))),Fraction(0))<=Fraction(int(b[i])) for i in range(len(A)))
   feasible=feasible and all(sum((Fraction(int(Ae[i,j]))*x[j] for j in range(len(c))),Fraction(0))==Fraction(int(be[i])) for i in range(len(Ae)))
   feasible=feasible and all(Fraction(lo)<=x[j]<=Fraction(hi) for j,(lo,hi) in enumerate(bounds))
   obj=sum((Fraction(int(c[j]))*x[j] for j in range(len(c))),Fraction(0))
   if feasible and obj<0: counterexample=(key,str(obj),[str(v) for v in x]);failed=('EXACT_COUNTEREXAMPLE',key)
   else: failed=('NO_EXACT_DUAL_OR_COUNTEREXAMPLE',key,float(result.fun),str(val))
   break
 if failed is None:
  for key,rec in proposed.items(): certs[key]=rec
  active.remove(row_to_test);total_replacements+=len(proposed)
  history.append({'row':row_to_test,'decision':'REDUNDANT','affected_cases':len(affected),'replacements':len(proposed)})
  print(f'  REMOVE: exact replacements PASS ({len(proposed)})',flush=True)
 else:
  decision='NECESSARY' if failed[0]=='EXACT_COUNTEREXAMPLE' else 'UNRESOLVED'
  if decision=='NECESSARY': necessary.append(row_to_test)
  else: unresolved.append(row_to_test)
  history.append({'row':row_to_test,'decision':decision,'affected_cases':len(affected),'failure':str(failed),'counterexample':counterexample})
  print('  KEEP:',decision,failed,flush=True)
 completed_rows.append(row_to_test);save_ckpt()

# Final verification: every case has an exact certificate using only active rows.
for key,rec in certs.items():
 target,cid,choices=key;X,Y=cells[cid]
 c,A,b,Ae,be,bounds=build_lp(target,X,Y,choices,active)
 if not verify_dual(c,A,b,Ae,be,bounds,rec['dual']):
  raise RuntimeError('final certificate invalid: '+str(key))
 if used_rows(rec['dual']) & (set(row_numbers)-active):
  raise RuntimeError('final certificate references deleted premise: '+str(key))

out={'status':'GREEDY_REDUCTION_EXACT_DUAL_CHECKED',
     'baseline_premise_rows':row_numbers,
     'remaining_premise_rows':sorted(active),
     'removed_rows':[x for x in row_numbers if x not in active],
     'necessary_rows':necessary,'unresolved_rows':unresolved,
     'history':history,'initial_certificate_count':len(d['certificates']),
     'final_certificate_count':len(certs),'lp_solves':total_solves,
     'replacement_certificates_generated':total_replacements,
     'final_all_8800_exact_certificates_valid':True,
     'original_archive_sha256':hashlib.sha256(open(ORIG,'rb').read()).hexdigest(),
     'checker_sha256':hashlib.sha256(open(CHECKER,'rb').read()).hexdigest()}
with open('RL027-D4-D6-GREEDY-REDUCTION-RESULT.json','w') as f:json.dump(out,f,indent=2)
print('\nFINAL_ACTIVE_COUNT:',len(active))
print('REMOVED_ROWS:',out['removed_rows'])
print('NECESSARY_ROWS:',necessary)
print('UNRESOLVED_ROWS:',unresolved)
print('LP_SOLVES:',total_solves,'REPLACEMENTS:',total_replacements)
print('FINAL_8800_CERTIFICATES: PASS')
print('RESULT_JSON_SHA256:',hashlib.sha256(open('RL027-D4-D6-GREEDY-REDUCTION-RESULT.json','rb').read()).hexdigest())
