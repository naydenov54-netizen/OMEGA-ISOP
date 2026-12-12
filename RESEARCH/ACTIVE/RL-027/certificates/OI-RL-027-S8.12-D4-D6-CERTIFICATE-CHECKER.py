#!/usr/bin/env python3
"""Standalone checker for OI-RL-027-S8.12-D4-D6-EXACT-CERTIFICATES.json.
Standard library only: no NumPy, no SciPy, no LP solver, no import of the verifier.
Usage: python3 OI-RL-027-S8.12-D4-D6-CERTIFICATE-CHECKER.py CERTIFICATES.json"""
import sys, json, hashlib
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import gcd

def need(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + str(msg))

raw = open(sys.argv[1], "rb").read()
d = json.loads(raw.decode("utf-8"))
JS = [J for r in (1,2,3) for J in combinations(range(1,5), r)]

# LR coefficients through Schur polynomials
def sign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i+1, len(p)):
            if p[i] > p[j]: s = -s
    return s
def mul(a, b):
    o = defaultdict(int)
    for k, v in a.items():
        for l, w in b.items():
            o[tuple(x+y for x, y in zip(k, l))] += v*w
    return o
def schur(lam, r):
    lam = list(lam) + [0]*(r-len(lam)); res = defaultdict(int)
    def rows(i, prev, wt):
        if i == r: res[tuple(wt)] += 1; return
        def cells(j, row):
            if j == lam[i]:
                w = wt[:]
                for v in row: w[v] += 1
                rows(i+1, row, w); return
            lo = row[-1] if row else 0
            if prev is not None: lo = max(lo, prev[j]+1)
            for v in range(lo, r): cells(j+1, row+[v])
        cells(0, [])
    rows(0, None, [0]*r)
    return res
def part(S):
    return tuple(S[i]-(i+1) for i in range(len(S)))[::-1]
def lr(a, b, c, r):
    rho = {tuple(r-1-p[i] for i in range(r)): sign(p) for p in permutations(range(r))}
    return mul(mul(schur(a, r), schur(b, r)), rho).get(tuple(c[i]+r-1-i for i in range(r)), 0)
triples = []
for r in (1,2,3):
    for I, J, K in product(combinations(range(1,5), r), repeat=3):
        a, b, c = part(I), part(J), part(K)
        if sum(a)+sum(b) == sum(c) and lr(a, b, c, r) > 0:
            triples.append((I, J, K))
need(len(triples) == 41, "LR triple count")
cand = {J: [] for J in JS}
for I, J, K in triples:
    for block in (4, 8):
        f = [0]*12
        for k in K: f[k-1] += 1; f[block+k-1] += 1
        for i in I: f[i-1] -= 1
        cand[J].append(f)

# Fourier-Motzkin reconstruction (row numbering)
def prim(v):
    g = 0
    for q in v: g = gcd(g, q)
    return tuple(q//g for q in v) if g else tuple(v)
init = []
for j, J in enumerate(JS):
    v = [0]*19
    for k in J: v[k-1] = 1
    v[4+j] = -1; init.append(v)
for a in range(3):
    v = [0]*19; v[a] = 1; v[a+1] = -1; init.append(v)
v = [1]*4 + [0]*14 + [-1]; init += [v, [-q for q in v]]
v = [0]*19; v[3] = 1; init.append(v)
rows = list(dict.fromkeys(prim(v) for v in init)); need(len(rows) == 20, "initial rows")
for col in (0, 1, 3, 2):
    P = [r for r in rows if r[col] > 0]; M = [r for r in rows if r[col] < 0]
    out = [r for r in rows if r[col] == 0]
    out += [prim([-q[col]*p[k] + p[col]*q[k] for k in range(19)]) for p in P for q in M]
    rows = list(dict.fromkeys(out))
fm = [r[4:] for r in rows if any(r)]
need(len(fm) == 1533, "FM row count")

# Facets from extreme rays, independent of Fourier-Motzkin
A20 = [list(v) for v in init]
def kernel(M, n):
    M = [[F(x) for x in r] for r in M]; piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; M[r] = [x/M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [x-f*y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    return [c for c in range(n) if c not in piv], piv, M
rays = set()
for s in range(1, 6):
    for S in combinations(range(20), s):
        free, piv, M = kernel([[A20[i][c] for i in S] for c in range(4)], s)
        if len(free) != 1: continue
        x = [F(0)]*s; x[free[0]] = F(1)
        for i, c in enumerate(piv): x[c] = -M[i][free[0]]
        if all(t > 0 for t in x):
            w = [sum(x[k]*A20[S[k]][4+c] for k in range(s)) for c in range(15)]
            den = 1
            for t in w: den = den*t.denominator//gcd(den, t.denominator)
            row = prim([int(t*den) for t in w])
            if any(row): rays.add(row)
need(len(rays) == 145, "extreme-ray row count")

TARGETS = (1,2,3,4,5,8,10)
prem = d["conventions"]["premise_rows"]
tgt = d["conventions"]["target_rows"]
need([t["row"] for t in tgt] == list(TARGETS), "target list")
need(all(tuple(t["coefficients"]) == fm[t["row"]-1] for t in tgt), "target coefficients")
need(len(prem) == 138, "premise count")
need(all(tuple(p["coefficients"]) == fm[p["row"]-1] for p in prem), "premise coefficients")
need(not {p["row"] for p in prem} & set(TARGETS), "target row used as premise")
P = {tuple(p["coefficients"]) for p in prem}; T = {fm[n-1] for n in TARGETS}
need(len(P) == 138 and len(T) == 7 and not (P & T) and P | T == rays, "premises+targets != 145 facets")

cells = []
for state in product((0,1,2), repeat=4):
    X = [i for i, s in enumerate(state) if s == 1]; Y = [i for i, s in enumerate(state) if s == 2]
    if X and Y: cells.append((X, Y))
need(len(cells) == 50, "support cells")

# Rows of A z <= b, in the documented order
base = []
for i in range(3):
    for off in (4, 8):
        q = [0]*26
        q[i+1] += 1; q[i] -= 1; q[off+i+1] += 1; q[off+i] -= 1
        base.append(q)
for j, J in enumerate(JS):
    for f in cand[J]:
        q = f + [0]*14; q[12+j] = -1; base.append(q)
for p in prem:
    r = p["coefficients"]
    base.append([0]*4 + [-r[14]]*4 + [0]*4 + [-x for x in r[:14]])
need(len(base) == 226, "inequality row count")
E = [[1]*4+[1]*4+[0]*18, [1]*4+[0]*4+[1]*4+[0]*14]
sparse = lambda q: [(j, v) for j, v in enumerate(q) if v]
base = [sparse(q) for q in base]; E = [sparse(q) for q in E]

expected = set()
for n in TARGETS:
    r = fm[n-1]; groups = [j for j in range(14) if r[j] < 0]
    for c in range(50):
        for ch in product(*[range(len(cand[JS[j]])) for j in groups]):
            expected.add((n, c, ch))

seen = set(); per = Counter(); maxden = 1; maxsup = 0; fails = []
for idx, c in enumerate(d["certificates"]):
    try:
        n = c["target_row"]; cid = c["support_cell_id"]; ch = tuple(c["candidate_choices_0based"])
        key = (n, cid, ch)
        assert key in expected and key not in seen, "case key"
        seen.add(key)
        X, Y = cells[cid]
        assert X == c["support_X_0based"] and Y == c["support_Y_0based"], "cell mismatch"
        lo = [0]*12 + [-1]*14
        hi = [1]*4 + [int(i in X) for i in range(4)] + [int(i in Y) for i in range(4)] + [1]*14
        r = fm[n-1]; obj = [0]*26
        for j, k in zip([j for j in range(14) if r[j] < 0], ch):
            for m in range(12): obj[m] -= (-r[j])*cand[JS[j]][k][m]
        for m in range(4, 8): obj[m] += r[14]
        du = c["dual"]; lhs = [F(0)]*26; val = F(0); sup = 0
        for name, n_idx in (("inequality", 226), ("equality", 2), ("lower_bounds", 26), ("upper_bounds", 26)):
            ids = [i for i, _ in du[name]]
            assert len(ids) == len(set(ids)) and all(0 <= i < n_idx for i in ids), "index"
            for i, s in du[name]:
                assert isinstance(s, str), "rational must be a string"
                v = F(s); maxden = max(maxden, v.denominator); sup += 1
                if name == "inequality":
                    assert v <= 0, "sign inequality"
                    for j, a in base[i]: lhs[j] += a*v
                elif name == "equality":
                    for j, a in E[i]: lhs[j] += a*v
                    val += v
                elif name == "lower_bounds":
                    assert v >= 0, "sign lower"
                    lhs[i] += v; val += lo[i]*v
                else:
                    assert v <= 0, "sign upper"
                    lhs[i] += v; val += hi[i]*v
        assert lhs == obj, "stationarity"
        assert val == 0 and F(du["dual_objective"]) == 0, "dual objective"
        maxsup = max(maxsup, sup); per[n] += 1
    except (AssertionError, KeyError, IndexError, ValueError, ZeroDivisionError) as e:
        fails.append((idx, repr(e)))
need(not fails, ("failed certificates", len(fails), fails[:5]))
need(seen == expected, ("coverage", len(expected-seen), "missing"))
need(d["metadata"]["number_of_exact_certificates"] == len(seen) == d["metadata"]["number_of_lp_cases"], "metadata count")
print("RECORDS:", len(d["certificates"]), "EXPECTED_CASES:", len(expected))
print("PER_ROW:", dict(sorted(per.items())))
print("FAILED:", len(fails), "MAX_DENOMINATOR:", maxden, "MAX_DUAL_SUPPORT:", maxsup)
print("PREMISE_ROWS: 138  AMBIENT_FACETS: 145  SUPPORT_CELLS: 50")
print("BYTES:", len(raw), "SHA256:", hashlib.sha256(raw).hexdigest())
print("RESULT: PASS")
