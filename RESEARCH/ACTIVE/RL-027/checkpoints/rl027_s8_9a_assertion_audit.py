"""Supplemental assertion-completeness audit for RL-027 S8.5-S8.6.
Standard library only. Exact rational arithmetic throughout.
This supplements, and does not modify, the original S8.9 script.
"""
from fractions import Fraction as F
import random


def min_candidate(p, r, eta):
    d = len(p)
    t = F(1) - sum(p[:r])
    if eta < t:
        return None, None
    eps = eta - t
    u = F(1, r)
    eps_u = sum((x-u for x in p[:r] if x > u), F(0))
    if eps >= eps_u:
        return [u]*r + [F(0)]*(d-r), None

    if eps == 0:
        alpha = max(p[:r])
    else:
        alpha = None
        for k in range(1, r+1):
            a = (sum(p[:k])-eps)/k
            if a <= p[k-1] and (k == r or a >= p[k]):
                alpha = a
                break
        if alpha is None:
            raise AssertionError("alpha active-set search failed")

    target = t + eps
    if target == 0:
        beta = min(p[:r])
    else:
        beta = None
        for ell in range(1, r+1):
            b = (sum(p[r-ell:r])+target)/ell
            if b >= p[r-ell] and (r-ell == 0 or b <= p[r-ell-1]):
                beta = b
                break
        if beta is None:
            raise AssertionError("beta active-set search failed")

    q = [min(max(x, beta), alpha) for x in p[:r]]
    return q + [F(0)]*(d-r), (alpha, beta, eps, t)


def max_candidate(p, r, eta):
    d = len(p)
    t = F(1) - sum(p[:r])
    if eta < t:
        return None
    if eta >= 1-p[0]:
        return [F(1)] + [F(0)]*(d-1)

    eps = eta-t
    q = [F(0)]*d
    q[0] = p[0]+eta
    remaining = eps
    for i in range(r-1, 0, -1):
        take = min(p[i], remaining)
        q[i] = p[i]-take
        remaining -= take
    assert remaining == 0
    return q


def tv(p, q):
    return sum(abs(x-y) for x, y in zip(p, q))/2


def purity(q):
    return sum(x*x for x in q)


def check_min(p, r, eta):
    q, kkt = min_candidate(p, r, eta)
    t = F(1)-sum(p[:r])
    if eta < t:
        assert q is None
        return

    assert q is not None
    assert all(x >= 0 for x in q), ("MIN nonnegativity", p, r, eta, q)
    assert sum(q) == 1, ("MIN normalization", p, r, eta, q)
    assert all(x == 0 for x in q[r:]), ("MIN rank support", p, r, eta, q)
    assert tv(p, q) <= eta, ("MIN trace-distance feasibility", p, r, eta, q)

    eps = eta-t
    u = F(1, r)
    eps_u = sum((x-u for x in p[:r] if x > u), F(0))
    if kkt is None:
        assert q[:r] == [u]*r
        assert eps >= eps_u
        assert purity(q) == F(1, r)
        return

    alpha, beta, eps, t = kkt
    assert alpha > beta
    assert beta < u < alpha
    removed = sum((p[i]-q[i] for i in range(r) if p[i] > q[i]), F(0))
    added = sum((q[i]-p[i] for i in range(r) if q[i] > p[i]), F(0))
    assert removed == eps
    assert added == t+eps
    assert tv(p, q) == eta

    # Exact KKT certificate for the active clipping branch.
    lam = -2*beta
    mu = 2*(alpha-beta)
    assert mu >= 0
    for pi, qi in zip(p[:r], q[:r]):
        if pi > alpha:
            subgrad = F(-1)
        elif pi < beta:
            subgrad = F(0)
        else:
            subgrad = (beta-pi)/(alpha-beta)
            assert -1 <= subgrad <= 0
        assert 2*qi + lam + mu*subgrad == 0

    # Deterministic feasible comparison points: checks only, not proof.
    for weights in ([1]*r, list(range(1, r+1)), list(range(r, 0, -1))):
        z = [F(w, sum(weights)) for w in weights] + [F(0)]*(len(p)-r)
        if tv(p, z) <= eta:
            assert purity(q) <= purity(z)


def check_max(p, r, eta):
    q = max_candidate(p, r, eta)
    t = F(1)-sum(p[:r])
    if eta < t:
        assert q is None
        return

    assert q is not None
    assert all(x >= 0 for x in q), ("MAX nonnegativity", p, r, eta, q)
    assert sum(q) == 1, ("MAX normalization", p, r, eta, q)
    assert all(x == 0 for x in q[r:]), ("MAX rank support", p, r, eta, q)
    assert tv(p, q) <= eta, ("MAX trace-distance feasibility", p, r, eta, q)
    assert q == sorted(q, reverse=True), ("MAX ordering", p, r, eta, q)

    partial = F(0)
    for k in range(1, r+1):
        partial += q[k-1]
        target = min(F(1), sum(p[:k])+eta)
        assert partial == target, ("MAX majorization partial sum", p, r, eta, k, partial, target)

    if eta < 1-p[0]:
        assert tv(p, q) == eta
    else:
        assert q[0] == 1
        assert tv(p, q) == 1-p[0]

    qlo, _ = min_candidate(p, r, eta)
    assert qlo is not None
    assert purity(qlo) <= purity(q), ("MIN/MAX ordering", p, r, eta, qlo, q)

    # Deterministic feasible comparison points: checks only, not proof.
    for weights in ([1]*r, list(range(1, r+1)), list(range(r, 0, -1))):
        z = [F(w, sum(weights)) for w in weights] + [F(0)]*(len(p)-r)
        if tv(p, z) <= eta:
            assert purity(z) <= purity(q)


def compositions(total, slots, prefix=()):
    if slots == 1:
        yield prefix+(total,)
    else:
        for x in range(total+1):
            yield from compositions(total-x, slots-1, prefix+(x,))


def main():
    random.seed(20261205)
    random_cases = 0
    for _ in range(20000):
        d = random.randint(1, 10)
        r = random.randint(1, d)
        weights = [random.randint(0, 100) for _ in range(d)]
        if not sum(weights):
            weights[0] = 1
        total = sum(weights)
        p = sorted([F(w, total) for w in weights], reverse=True)
        t = F(1)-sum(p[:r])
        etas = {
            F(random.randint(0, 1200), 1000),
            t,
            max(F(0), t-F(1, 1000)),
            F(1)-p[0],
            min(F(1), t+F(1, 3)),
        }
        for eta in etas:
            check_min(p, r, eta)
            check_max(p, r, eta)
            random_cases += 1

    exhaustive_cases = 0
    for d in range(1, 6):
        for total in range(1, 9):
            for comp in compositions(total, d):
                p = sorted([F(x, total) for x in comp], reverse=True)
                for r in range(1, d+1):
                    t = F(1)-sum(p[:r])
                    eps_u = sum((x-F(1, r) for x in p[:r] if x > F(1, r)), F(0))
                    etas = {
                        F(0), F(1), t, max(F(0), t-F(1, 100)),
                        min(F(1), 1-p[0]), min(F(1), t+eps_u),
                    }
                    etas.update(F(k, 10) for k in range(11))
                    for eta in etas:
                        check_min(p, r, eta)
                        check_max(p, r, eta)
                        exhaustive_cases += 1

    print("RL-027 S8.9-A SUPPLEMENTAL ASSERTION AUDIT")
    print("ARITHMETIC=EXACT_FRACTION")
    print("RANDOM_CASES=", random_cases)
    print("EXHAUSTIVE_COMPOSITION_AND_BOUNDARY_CASES=", exhaustive_cases)
    print("CHECKS=MIN_PRIMAL_FEASIBILITY, MIN_THRESHOLD_IDENTITIES, MIN_KKT_STATIONARITY,")
    print("       MAX_PRIMAL_FEASIBILITY, MAX_TRACE_DISTANCE, MAX_ORDERING,")
    print("       MAX_MAJORITIZATION_PARTIAL_SUMS, BOUNDARY_AND_DEGENERACY")
    print("RESULT=ALL_ASSERTIONS_PASSED")
    print("LIMIT=FINITE_TESTS_ONLY; ANALYTICAL_PROOFS_REMAIN_PRIMARY")


if __name__ == "__main__":
    main()
