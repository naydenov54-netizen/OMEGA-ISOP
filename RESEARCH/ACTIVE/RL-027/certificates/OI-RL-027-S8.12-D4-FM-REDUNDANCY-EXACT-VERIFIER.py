from fractions import Fraction
import math
import numpy as np
from scipy.optimize import linprog

# Reconstruct the exact 20-inequality common-T system.
JSETS = [
    (1,), (2,), (3,), (4,),
    (1,2), (1,3), (1,4), (2,3), (2,4), (3,4),
    (1,2,3), (1,2,4), (1,3,4), (2,3,4)
]
N = 19  # t1..t4, 14 envelope variables, delta

def normalize(v):
    g = 0
    for q in v:
        g = math.gcd(g, abs(int(q)))
    return tuple(int(q)//g for q in v) if g else tuple(int(q) for q in v)

rows = []
for j, J in enumerate(JSETS):
    v = [0]*N
    for k in J:
        v[k-1] = 1
    v[4+j] = -1
    rows.append(normalize(v))

for a,b in ((1,2),(2,3),(3,4)):
    v = [0]*N
    v[a-1], v[b-1] = 1, -1
    rows.append(normalize(v))

v = [0]*N
for k in range(4):
    v[k] = 1
v[-1] = -1
rows.append(normalize(v))
rows.append(normalize([-q for q in v]))

# t4 >= 0 is the fourth ordering/nonnegativity condition.
v = [0]*N
v[3] = 1
rows.append(normalize(v))
rows = list(dict.fromkeys(rows))
assert len(rows) == 20

# Exact Fourier-Motzkin elimination: t1, t2, t4, t3.
stage_counts = [len(rows)]
stage_partition_counts = []
for col in (0,1,3,2):
    P = [r for r in rows if r[col] > 0]
    M = [r for r in rows if r[col] < 0]
    Z = [r for r in rows if r[col] == 0]
    out = list(Z)
    for p in P:
        for q in M:
            out.append(normalize([
                (-q[col])*p[k] + p[col]*q[k] for k in range(N)
            ]))
    rows = list(dict.fromkeys(out))
    stage_partition_counts.append((len(P),len(M),len(Z),len(rows)))
    stage_counts.append(len(rows))

assert stage_counts == [20,19,34,121,1534]
assert stage_partition_counts == [
    (9,1,10,19), (5,5,9,34), (9,12,13,121), (33,53,35,1534)
]
assert sum(1 for r in rows if not any(r)) == 1
rows = [r[4:] for r in rows if any(r)]
assert len(rows) == 1533
assert len(set(rows)) == 1533
assert all(len(r) == 15 for r in rows)
assert max(abs(q) for r in rows for q in r) == 10

A = np.asarray(rows, dtype=float)
M = len(rows)
zero = np.zeros(15)

def rationalize(v):
    return [Fraction(float(q)).limit_denominator(10**8) for q in v]

redundant = []
irredundant = []
support_histogram = {}
max_red_denominator = 1

for i in range(M):
    target = A[i]
    others = np.delete(A, i, axis=0)

    # First search for a conic representation of the target row
    # by the other rows. The floating solver only proposes a basis.
    res = linprog(
        np.zeros(M-1),
        A_eq=others.T,
        b_eq=target,
        bounds=[(0,None)]*(M-1),
        method="highs"
    )

    if res.success:
        lam = rationalize(res.x)
        nz = [(k,q) for k,q in enumerate(lam) if q]
        exact_sum = [
            sum((q*rows[k if k < i else k+1][c]
                 for k,q in nz), Fraction(0))
            for c in range(15)
        ]
        assert all(q >= 0 for _,q in nz)
        assert exact_sum == [Fraction(q) for q in rows[i]]
        redundant.append(i+1)
        support_histogram[len(nz)] = support_histogram.get(len(nz),0)+1
        if nz:
            max_red_denominator = max(
                max_red_denominator, max(q.denominator for _,q in nz)
            )
    else:
        # A rational point satisfying all other inequalities but
        # violating this one is an exact irredundancy witness.
        b_ub = np.r_[np.zeros(M-1), -1.0]
        A_ub = np.vstack([-others, target])
        witness = linprog(
            zero,
            A_ub=A_ub,
            b_ub=b_ub,
            bounds=[(None,None)]*15,
            method="highs"
        )
        assert witness.success
        z = rationalize(witness.x)
        values = [
            sum((Fraction(a)*q for a,q in zip(row,z)), Fraction(0))
            for row in rows
        ]
        assert values[i] <= -1
        assert all(values[j] >= 0 for j in range(M) if j != i)
        irredundant.append(i+1)
        assert max(q.denominator for q in z) <= 6

assert len(redundant) == 1388
assert len(irredundant) == 145
assert support_histogram == {2:771, 3:434, 4:168, 5:15}
assert max_red_denominator == 129

# Strict interior point proves the projected polyhedron is full-dimensional.
z0 = [Fraction(-100)]*14 + [Fraction(10)]
slacks = [
    sum((Fraction(a)*q for a,q in zip(row,z0)), Fraction(0))
    for row in rows
]
assert min(slacks) == 10
assert max(slacks) == 1900
assert all(q > 0 for q in slacks)

print("FM_STAGE_COUNTS:", stage_counts)
print("FM_PARTITIONS:", stage_partition_counts)
print("NONTRIVIAL_UNIQUE_ROWS:", M)
print("REDUNDANT_EXACT:", len(redundant))
print("IRREDUNDANT_EXACT:", len(irredundant))
print("REDUNDANCY_CERTIFICATE_SUPPORT_HISTOGRAM:", support_histogram)
print("MAX_REDUNDANCY_CERTIFICATE_DENOMINATOR:", max_red_denominator)
print("MAX_IRREDUNDANCY_WITNESS_DENOMINATOR: 6")
print("IRREDUNDANT_ROW_INDICES_1_BASED:", irredundant)
print("FULL_DIMENSION_STRICT_SLACK_RANGE:", min(slacks), max(slacks))
print("ALL_EXACT_RATIONAL_CHECKS: PASS")
