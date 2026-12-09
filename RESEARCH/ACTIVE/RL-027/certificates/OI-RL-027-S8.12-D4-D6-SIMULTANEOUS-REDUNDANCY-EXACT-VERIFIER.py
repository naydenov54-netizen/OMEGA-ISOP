# OMEGA-ISOP / RL-027 / S8.12 / d=4
# D6 simultaneous-deletion verifier.
# Base: RESEARCH/ACTIVE/RL-027/certificates/OI-RL-027-S8.12-D4-REALIZABLE-IMAGE-REDUNDANCY-EXACT-VERIFIER.py
# The 145 facet indices are taken from the exact FM checkpoint.
# All seven target rows are excluded from the premise set.
# The 138 remaining facet rows are the only projected-row premises.
# The script generates 8800 exact rational dual certificates and writes
# OI-RL-027-S8.12-D4-D6-EXACT-CERTIFICATES.json.
# Floating-point HiGHS output only proposes multipliers; Fraction checks
# exact signs, all stationarity identities, and exact zero dual objectives.
from fractions import Fraction
from itertools import combinations, product
from collections import Counter
import json
import math
import numpy as np
from scipy.optimize import linprog

# Exact d=4 Horn candidate reconstruction and FM projection.
JSETS = [
    (1,), (2,), (3,), (4,),
    (1,2), (1,3), (1,4), (2,3), (2,4), (3,4),
    (1,2,3), (1,2,4), (1,3,4), (2,3,4)
]

def normalize(v):
    g = 0
    for q in v:
        g = math.gcd(g, abs(int(q)))
    return tuple(int(q)//g for q in v) if g else tuple(int(q) for q in v)

def partition_from_subset(S, r):
    vals = [S[-1]-r] + [S[k]-(k+1) for k in range(r-2, -1, -1)]
    return tuple(v for v in vals if v > 0)

def lr_coefficient(lam, mu, nu):
    if len(lam) > len(nu):
        return 0
    if any((lam[i] if i < len(lam) else 0) > nu[i] for i in range(len(nu))):
        return 0
    cells = []
    for i, nrow in enumerate(nu):
        inner = lam[i] if i < len(lam) else 0
        for col in range(inner+1, nrow+1):
            cells.append((i, col))
    if len(cells) != sum(mu):
        return 0
    cells.sort(key=lambda q: (q[0], -q[1]))
    counts = [0]*len(mu)
    assignment = {}
    total = 0

    def visit(pos):
        nonlocal total
        if pos == len(cells):
            if counts == list(mu):
                total += 1
            return
        row, col = cells[pos]
        right = assignment.get((row, col+1))
        above = assignment.get((row-1, col))
        for value in range(1, len(mu)+1):
            if counts[value-1] >= mu[value-1]:
                continue
            if right is not None and value > right:
                continue
            if above is not None and above >= value:
                continue
            counts[value-1] += 1
            if all(counts[j] >= counts[j+1] for j in range(len(mu)-1)):
                assignment[(row, col)] = value
                visit(pos+1)
                del assignment[(row, col)]
            counts[value-1] -= 1

    visit(0)
    return total

triples = []
for r in (1, 2, 3):
    subsets = list(combinations(range(1, 5), r))
    for I in subsets:
        for J in subsets:
            for K in subsets:
                li = partition_from_subset(I, r)
                lj = partition_from_subset(J, r)
                lk = partition_from_subset(K, r)
                if lr_coefficient(li, lj, lk) > 0:
                    triples.append((I, J, K))
assert len(triples) == 41

# Candidate affine forms in z=(D1..D4,x1..x4,y1..y4).
candidates = {J: [] for J in JSETS}
for I, J, K in triples:
    for block in (4, 8):
        f = np.zeros(12, dtype=np.int64)
        for k in K:
            f[k-1] += 1
            f[block+k-1] += 1
        for i in I:
            f[i-1] -= 1
        candidates[J].append(f)
assert [len(candidates[J]) for J in JSETS] == [8,6,4,2,12,12,6,6,4,2,8,6,4,2]

# Exact 20-row common-T system. The t4>=0 row is essential.
N = 19
initial = []
for j, J in enumerate(JSETS):
    v = [0]*N
    for k in J:
        v[k-1] = 1
    v[4+j] = -1
    initial.append(normalize(v))
for a, b in ((1,2), (2,3), (3,4)):
    v = [0]*N
    v[a-1], v[b-1] = 1, -1
    initial.append(normalize(v))
v = [0]*N
for k in range(4):
    v[k] = 1
v[-1] = -1
initial.extend((normalize(v), normalize([-q for q in v])))
v = [0]*N
v[3] = 1
initial.append(normalize(v))
rows = list(dict.fromkeys(initial))
assert len(rows) == 20

for col in (0, 1, 3, 2):
    P = [r for r in rows if r[col] > 0]
    M = [r for r in rows if r[col] < 0]
    Z = [r for r in rows if r[col] == 0]
    out = list(Z)
    for p in P:
        for q in M:
            out.append(normalize([(-q[col])*p[k] + p[col]*q[k] for k in range(N)]))
    rows = list(dict.fromkeys(out))
assert [len(rows)] == [1534]
fm = [r[4:] for r in rows if any(r)]
assert len(fm) == 1533 and len(set(fm)) == 1533
assert all(r[14] > 0 and all(q <= 0 for q in r[:14]) for r in fm)

# All 50 nonempty disjoint support-cell closures.
cells = []
for state in product((0,1,2), repeat=4):
    X = {i for i, s in enumerate(state) if s == 1}
    Y = {i for i, s in enumerate(state) if s == 2}
    if X and Y:
        cells.append((X, Y))
assert len(cells) == 50

# Rows that were facets in the unrestricted R^15 projection.
# They are tested here for redundancy after spectral realization.
TARGET_ROWS = (1, 2, 3, 4, 5, 8, 10)
EXPECTED = {
    1: { (2,): 1, (1,3,4): 1 },
    2: { (1,4): 1, (2,3): 1 },
    3: { (1,3): 1, (2,4): 1 },
    4: { (1,): 1, (2,3,4): 1 },
    5: { (4,): 1, (1,2,3): 1 },
    8: { (1,2): 1, (3,4): 1 },
    10: { (2,): 2, (3,4): 1 }
}

FACET_ROW_NUMBERS = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,18,20,21,23,24,25,27,30,31,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,63,69,70,73,77,78,87,88,91,92,100,115,140,142,143,147,151,155,181,189,190,191,192,193,194,195,196,197,198,199,242,246,250,294,299,301,304,347,348,349,350,351,357,358,399,400,401,402,403,410,411,419,434,452,453,503,505,512,550,597,604,645,646,647,648,649,653,654,655,656,657,658,693,699,703,739,747,749,752,787,789,791,806,909,910,912,939,1026,1029,1068,1072,1281,1324,1325,1358,1374,1502,1533]
RETAINED_FACET_INDICES = tuple(k-1 for k in FACET_ROW_NUMBERS if k not in TARGET_ROWS)
assert len(FACET_ROW_NUMBERS) == 145
assert len(RETAINED_FACET_INDICES) == 138
assert set(TARGET_ROWS).issubset(set(FACET_ROW_NUMBERS))

def build_lp(row_index, X, Y, selected):
    target = fm[row_index]
    groups = [j for j, a in enumerate(target[:14]) if a < 0]
    n = 26  # D,x,y,L_1,...,L_14
    objective = np.zeros(n, dtype=np.int64)
    for j in groups:
        objective[:12] -= (-target[j])*selected[j]
    objective[4:8] += target[14]

    Aub, bub = [], []
    # Sorted p=D+x and b=D+y.
    for i in range(3):
        q = np.zeros(n, dtype=np.int64)
        q[i+1], q[i], q[4+i+1], q[4+i] = 1, -1, 1, -1
        Aub.append(q); bub.append(0)
        q = np.zeros(n, dtype=np.int64)
        q[i+1], q[i], q[8+i+1], q[8+i] = 1, -1, 1, -1
        Aub.append(q); bub.append(0)

    # Epigraph L_J >= every Horn candidate in group J.
    for j, J in enumerate(JSETS):
        for f in candidates[J]:
            q = np.zeros(n, dtype=np.int64)
            q[:12] = f
            q[12+j] = -1
            Aub.append(q); bub.append(0)

    # Exactly the other 138 unrestricted-space facets.
    # All seven target rows are excluded simultaneously.
    for ii in RETAINED_FACET_INDICES:
        r = fm[ii]
        q = np.zeros(n, dtype=np.int64)
        q[4:8] = -r[14]
        q[12:26] = -np.asarray(r[:14], dtype=np.int64)
        Aub.append(q); bub.append(0)

    Aeq = np.zeros((2,n), dtype=np.int64)
    Aeq[0,:4] = 1; Aeq[0,4:8] = 1
    Aeq[1,:4] = 1; Aeq[1,8:12] = 1
    beq = np.array([1,1], dtype=np.int64)

    bounds = (
        [(0,1)]*4
        + [(0,1) if i in X else (0,0) for i in range(4)]
        + [(0,1) if i in Y else (0,0) for i in range(4)]
        + [(-1,1)]*14
    )
    return objective, np.asarray(Aub,dtype=np.int64), np.asarray(bub,dtype=np.int64), Aeq, beq, bounds

def verify_exact_dual(c, A, b, Ae, be, bounds, result):
    # Floating LP output only proposes multipliers. Every accepted
    # multiplier is rationalized and checked exactly below.
    yi = np.flatnonzero(np.abs(result.ineqlin.marginals) > 1e-12)
    ei = np.flatnonzero(np.abs(result.eqlin.marginals) > 1e-12)
    li = np.flatnonzero(np.abs(result.lower.marginals) > 1e-12)
    ui = np.flatnonzero(np.abs(result.upper.marginals) > 1e-12)
    yu = {int(i): Fraction(float(result.ineqlin.marginals[i])).limit_denominator(10**8) for i in yi}
    ye = {int(i): Fraction(float(result.eqlin.marginals[i])).limit_denominator(10**8) for i in ei}
    yl = {int(i): Fraction(float(result.lower.marginals[i])).limit_denominator(10**8) for i in li}
    yh = {int(i): Fraction(float(result.upper.marginals[i])).limit_denominator(10**8) for i in ui}

    assert all(v <= 0 for v in yu.values())
    assert all(v >= 0 for v in yl.values())
    assert all(v <= 0 for v in yh.values())

    for j in range(len(c)):
        lhs = sum((Fraction(int(A[i,j]))*v for i,v in yu.items()), Fraction(0))
        lhs += sum((Fraction(int(Ae[i,j]))*v for i,v in ye.items()), Fraction(0))
        lhs += yl.get(j, Fraction(0)) + yh.get(j, Fraction(0))
        assert lhs == Fraction(int(c[j])), ("stationarity", j, lhs, c[j])

    dual_objective = sum((Fraction(int(b[i]))*v for i,v in yu.items()), Fraction(0))
    dual_objective += sum((Fraction(int(be[i]))*v for i,v in ye.items()), Fraction(0))
    dual_objective += sum((Fraction(bounds[j][0])*v for j,v in yl.items()), Fraction(0))
    dual_objective += sum((Fraction(bounds[j][1])*v for j,v in yh.items()), Fraction(0))
    assert dual_objective == 0, dual_objective

    all_multipliers = list(yu.values()) + list(ye.values()) + list(yl.values()) + list(yh.values())
    cert = {
        "inequality": [[i, str(v)] for i,v in sorted(yu.items())],
        "equality": [[i, str(v)] for i,v in sorted(ye.items())],
        "lower_bounds": [[i, str(v)] for i,v in sorted(yl.items())],
        "upper_bounds": [[i, str(v)] for i,v in sorted(yh.items())],
        "dual_objective": str(dual_objective)
    }
    return max((v.denominator for v in all_multipliers), default=1), len(all_multipliers), cert

total_checks = 0
global_max_denominator = 1
global_max_support = 0
row_checks = {}
certificate_records = []
for row_number in TARGET_ROWS:
    row_index = row_number-1
    r = fm[row_index]
    groups = [j for j,a in enumerate(r[:14]) if a < 0]
    actual = {JSETS[j]: -r[j] for j in groups}
    assert actual == EXPECTED[row_number]
    combinations_of_candidates = list(product(*[range(len(candidates[JSETS[j]])) for j in groups]))
    checks = 0
    row_max_denominator = 1
    row_max_support = 0

    for X, Y in cells:
        for choices in combinations_of_candidates:
            selected = {j: candidates[JSETS[j]][choice] for j,choice in zip(groups,choices)}
            c, A, b, Ae, be, bounds = build_lp(row_index, X, Y, selected)
            result = linprog(c, A_ub=A, b_ub=b, A_eq=Ae, b_eq=be,
                             bounds=bounds, method="highs")
            assert result.success, (row_number, sorted(X), sorted(Y), choices, result.message)
            den, support, cert = verify_exact_dual(c, A, b, Ae, be, bounds, result)
            certificate_records.append({
                "target_row": row_number,
                "support_X_0based": sorted(X),
                "support_Y_0based": sorted(Y),
                "candidate_choices_0based": list(choices),
                "dual": cert
            })
            row_max_denominator = max(row_max_denominator, den)
            row_max_support = max(row_max_support, support)
            checks += 1

    expected_checks = 50*math.prod(len(candidates[JSETS[j]]) for j in groups)
    assert checks == expected_checks
    row_checks[row_number] = checks
    total_checks += checks
    global_max_denominator = max(global_max_denominator, row_max_denominator)
    global_max_support = max(global_max_support, row_max_support)
    print("ROW", row_number, "EXACT_DUAL_CERTIFICATES", checks,
          "MAX_DENOMINATOR", row_max_denominator,
          "MAX_DUAL_SUPPORT", row_max_support)

assert total_checks == 8800
assert len(certificate_records) == 8800
with open("OI-RL-027-S8.12-D4-D6-EXACT-CERTIFICATES.json", "w", encoding="utf-8") as f:
    json.dump({
        "status": "EXACT_RATIONAL_CERTIFICATES_VERIFIED",
        "target_rows": list(TARGET_ROWS),
        "premise_facets_1based": [k for k in FACET_ROW_NUMBERS if k not in TARGET_ROWS],
        "certificate_count": len(certificate_records),
        "certificates": certificate_records
    }, f, ensure_ascii=False, separators=(",", ":"))
print("TOTAL_EXACT_DUAL_CERTIFICATES:", total_checks)
print("GLOBAL_MAX_DENOMINATOR:", global_max_denominator)
print("GLOBAL_MAX_DUAL_SUPPORT:", global_max_support)
print("RESULT: D6 VERIFIED: ALL SEVEN TARGET ROWS FOLLOW FROM EXACTLY THE OTHER 138 FACETS.")
print("SCOPE: ALL SEVEN TARGET ROWS OMITTED; ONLY 138 RETAINED FACETS USED ON EACH SUPPORT-CELL/CANDIDATE CASE.")
print("NOT ESTABLISHED: MINIMAL GLOBAL IMAGE DESCRIPTION OR MINIMALITY OF THE 138-FACET PREMISE SET.")
