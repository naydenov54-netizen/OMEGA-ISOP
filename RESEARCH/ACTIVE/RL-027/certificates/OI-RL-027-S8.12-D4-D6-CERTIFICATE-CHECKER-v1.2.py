#!/usr/bin/env python3
"""OMEGA-ISOP RL-027 S8.12 d=4 D6 certificate checker, v1.2 (hardened).

Standard library only. No assert statements: every check stays active under
python3 -O and -OO. Sparse dual entries must be nonzero and strictly ordered.
Exit code 0 and "RESULT: PASS" only if all checks pass.

Usage: python3 OI-RL-027-S8.12-D4-D6-CERTIFICATE-CHECKER-v1.2.py CERTIFICATES.json

Scope: validates the content of a certificate archive. Byte identity of a
particular file is established separately by its SHA256.
Derived from the v1.1 source submitted inline by the user on 2026-12-10.
"""
import sys, json, hashlib
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import gcd

class CheckError(Exception):
    pass

def need(cond, msg):
    if not cond:
        raise CheckError(str(msg))

def no_duplicate_keys(pairs):
    o = {}
    for k, v in pairs:
        need(k not in o, "duplicate JSON key: " + k)
        o[k] = v
    return o

def no_constant(s):
    raise CheckError("non-finite JSON number: " + s)

def keys(o, names, where):
    need(type(o) is dict, where + ": not an object")
    need(set(o) == set(names), where + ": wrong field set, difference " + str(sorted(set(o) ^ set(names))))

def same(a, b):
    """equality including JSON types (1, 1.0 and true are different)"""
    if type(a) is not type(b): return False
    if type(a) is dict: return set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    if type(a) is list: return len(a) == len(b) and all(map(same, a, b))
    return a == b

def intlist(a, where):
    need(type(a) is list and all(type(x) is int for x in a), where + ": not a list of integers")
    return a

def rational(s):
    need(type(s) is str, "rational must be a string")
    v = F(s)
    need(str(v) == s, "rational not in canonical p/q form: " + s[:40])
    return v

# Expected archive description (identity of this specific archive)
EXPECTED_METADATA = {'project': 'OMEGA-ISOP', 'research_line': 'RL-027', 'target': 'S8.12 / d=4 / D6', 'evidence_class': 'RESEARCH RESULTS ONLY', 'verifier_filename': 'OI-RL-027-S8.12-D4-D6-SIMULTANEOUS-REDUNDANCY-EXACT-VERIFIER.py', 'verifier_sha256': 'd3183a94c8374c3082d4edc60349d90a1ab2b88708a091c7518fedc235b7c8ab', 'repository_head_at_execution': 'b26c2e624e567c79375294475953ea2e6516dcef', 'verification_date': '2026-12-10', 'environment': 'Python 3.13.18, NumPy 2.5.3, SciPy 1.18.1 (HiGHS)', 'number_of_retained_facets': 138, 'number_of_support_cell_closures': 50, 'number_of_lp_cases': 8800, 'number_of_exact_certificates': 8800, 'verification_status': 'EXACT_RATIONAL_CERTIFICATES_VERIFIED'}
EXPECTED_CONVENTION_TEXT = {'variables': 'z=(D1..D4,x1..x4,y1..y4,L_1..L_14); p=D+x, b=D+y; L order follows envelope_groups; row coefficients are (L_1..L_14,delta) with row>=0 and delta=x1+x2+x3+x4', 'primal': 'min c.z subject to A z<=b, E z=(1,1), l<=z<=u; c = k*delta - sum_J w_J*f_selected', 'inequality_index': '0-5 sortedness (i=1,2,3; p then b); 6-87 epigraph f-L_J<=0 in envelope_groups order; 88-225 premise_rows in listed order', 'equality_index': '0: sum(D+x)=1; 1: sum(D+y)=1', 'bounds': 'D in [0,1]; x_i in [0,1] if i in X else 0; y_i in [0,1] if i in Y else 0; L in [-1,1]', 'dual_identity': 'c = A^T u + E^T v + g_l + g_u; u<=0, g_l>=0, g_u<=0, v free; dual_objective = b.u + 1.v + l.g_l + u_bound.g_u = 0', 'support_cell_id': '0-based, lexicographic over states {0:neither,1:X,2:Y}^4 with X and Y nonempty'}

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
for col in (0,1,3,2):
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

TARGETS = [1,2,3,4,5,8,10]

# Ambient facets by row number: FM rows that are extreme-ray rows
need(rays <= set(fm), "an extreme-ray row is missing from the FM output")
facet_numbers = [n for n in range(1, 1534) if fm[n-1] in rays]
need(len(facet_numbers) == 145 and set(TARGETS) <= set(facet_numbers), "facet numbering")
PREMISES = [n for n in facet_numbers if n not in TARGETS]
need(len(PREMISES) == 138, "premise count")

cells = []
for state in product((0,1,2), repeat=4):
    X = [i for i, s in enumerate(state) if s == 1]; Y = [i for i, s in enumerate(state) if s == 2]
    if X and Y: cells.append((X, Y))
need(len(cells) == 50, "support cells")

# Rows of A z <= 0, in the documented order
base = []
for i in range(3):
    for off in (4, 8):
        q = [0]*26
        q[i+1] += 1; q[i] -= 1; q[off+i+1] += 1; q[off+i] -= 1
        base.append(q)
for j, J in enumerate(JS):
    for f in cand[J]:
        q = f + [0]*14; q[12+j] = -1; base.append(q)
for n in PREMISES:
    r = fm[n-1]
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
need(len(expected) == 8800, "expected case count")

def groups_table():
    out = []
    for J in JS:
        L = [{"I": list(I), "J": list(J2), "K": list(K), "spectrum": s}
             for I, J2, K in triples if J2 == J for s in ("p", "b")]
        out.append({"J": list(J), "candidates": L})
    return out

def check_archive(d):
    keys(d, ("metadata", "conventions", "certificates"), "top level")
    meta, conv, certs = d["metadata"], d["conventions"], d["certificates"]
    keys(meta, EXPECTED_METADATA, "metadata")
    for k, v in EXPECTED_METADATA.items():
        need(same(meta[k], v), "metadata." + k + " differs from expected value")
    need(meta["number_of_retained_facets"] == len(PREMISES), "metadata facet count")
    need(meta["number_of_support_cell_closures"] == len(cells), "metadata cell count")
    need(meta["number_of_lp_cases"] == meta["number_of_exact_certificates"] == len(expected), "metadata case count")
    keys(conv, list(EXPECTED_CONVENTION_TEXT) + ["envelope_groups", "target_rows", "premise_rows"], "conventions")
    for k, v in EXPECTED_CONVENTION_TEXT.items():
        need(same(conv[k], v), "conventions." + k + " differs from expected text")
    need(same(conv["envelope_groups"], groups_table()), "envelope_groups differ from reconstruction")
    rowlist = lambda nums: [{"row": n, "coefficients": list(fm[n-1])} for n in nums]
    need(same(conv["target_rows"], rowlist(TARGETS)), "target_rows differ from reconstruction")
    need(same(conv["premise_rows"], rowlist(PREMISES)), "premise_rows differ from reconstruction")

    need(type(certs) is list, "certificates: not a list")
    seen = set(); per = Counter(); maxden = 1; maxsup = 0
    for idx, c in enumerate(certs):
        try:
            keys(c, ("target_row", "support_cell_id", "support_X_0based", "support_Y_0based",
                     "candidate_choices_0based", "dual"), "record")
            n, cid = c["target_row"], c["support_cell_id"]
            need(type(n) is int and type(cid) is int, "target_row/support_cell_id type")
            ch = tuple(intlist(c["candidate_choices_0based"], "choices"))
            key = (n, cid, ch)
            need(key in expected, "case key invalid (target, cell or candidate choice)")
            need(key not in seen, "duplicate case key")
            seen.add(key)
            X, Y = cells[cid]
            need(same(c["support_X_0based"], X) and same(c["support_Y_0based"], Y), "support cell mismatch")
            lo = [0]*12 + [-1]*14
            hi = [1]*4 + [int(i in X) for i in range(4)] + [int(i in Y) for i in range(4)] + [1]*14
            r = fm[n-1]; obj = [0]*26
            for j, k in zip([j for j in range(14) if r[j] < 0], ch):
                for m in range(12): obj[m] -= (-r[j])*cand[JS[j]][k][m]
            for m in range(4, 8): obj[m] += r[14]
            du = c["dual"]
            keys(du, ("inequality", "equality", "lower_bounds", "upper_bounds", "dual_objective"), "dual")
            lhs = [F(0)]*26; val = F(0); sup = 0
            for name, size in (("inequality", 226), ("equality", 2), ("lower_bounds", 26), ("upper_bounds", 26)):
                need(type(du[name]) is list, name + ": not a list")
                used = set()
                previous = -1
                for item in du[name]:
                    need(type(item) is list and len(item) == 2, name + ": entry is not a pair")
                    i, s = item
                    need(type(i) is int and 0 <= i < size and i not in used, name + ": bad or repeated index")
                    need(i > previous, name + ": indices must be strictly increasing")
                    previous = i
                    used.add(i)
                    v = rational(s)
                    need(v != 0, name + ": zero multiplier is not allowed")
                    maxden = max(maxden, v.denominator); sup += 1
                    if name == "inequality":
                        need(v <= 0, "sign inequality")
                        for j, a in base[i]: lhs[j] += a*v
                    elif name == "equality":
                        for j, a in E[i]: lhs[j] += a*v
                        val += v
                    elif name == "lower_bounds":
                        need(v >= 0, "sign lower")
                        lhs[i] += v; val += lo[i]*v
                    else:
                        need(v <= 0, "sign upper")
                        lhs[i] += v; val += hi[i]*v
            need(len(lhs) == len(obj) == 26, "stationarity dimension")
            for j in range(26):
                need(lhs[j] == obj[j], "stationarity component " + str(j))
            need(rational(du["dual_objective"]) == val, "stored dual objective differs from computed")
            need(val == 0, "dual objective is not zero")
            maxsup = max(maxsup, sup); per[n] += 1
        except CheckError as e:
            raise CheckError("record " + str(idx) + ": " + str(e))
    need(len(certs) == len(expected), "record count " + str(len(certs)) + " != " + str(len(expected)))
    need(seen == expected, "coverage: " + str(len(expected - seen)) + " cases missing")
    return per, maxden, maxsup

def main():
    need(len(sys.argv) == 2, "usage: checker CERTIFICATES.json")
    with open(sys.argv[1], "rb") as f:
        raw = f.read()
    d = json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicate_keys, parse_constant=no_constant)
    per, maxden, maxsup = check_archive(d)
    print("RECORDS:", len(d["certificates"]), "EXPECTED_CASES:", len(expected))
    print("PER_ROW:", dict(sorted(per.items())))
    print("FAILED: 0 MAX_DENOMINATOR:", maxden, "MAX_DUAL_SUPPORT:", maxsup)
    print("PREMISE_ROWS:", len(PREMISES), " AMBIENT_FACETS:", len(facet_numbers), " SUPPORT_CELLS:", len(cells))
    print("BYTES:", len(raw), "SHA256:", hashlib.sha256(raw).hexdigest())
    print("RESULT: PASS")

try:
    main()
except Exception as e:
    print("FAIL:", type(e).__name__, str(e)[:300], file=sys.stderr)
    sys.exit(1)
