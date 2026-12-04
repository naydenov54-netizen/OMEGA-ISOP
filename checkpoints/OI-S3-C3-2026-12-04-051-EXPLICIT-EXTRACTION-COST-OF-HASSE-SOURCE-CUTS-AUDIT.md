# OMEGA-ISOP AUDIT 51
## EXPLICIT EXTRACTION COST OF HASSE SOURCE CUTS

**Date:** 2026-12-04  
**Status:** RESEARCH RESULTS ONLY  
**Scope:** Internal finite-DAG mathematics only. No Frozen Core modification.

---

## 1. Fixed construction

Let P=(Q,<=) be a finite poset with |Q|=n. Let H(P) be its Hasse DAG, oriented from smaller to larger elements. Add two vertices u,v, add x->u for every x in Q, and add e=(u,v). Let G be the resulting DAG and G_e=G-e.

For every x in Q, define:

X_x = Reach_{G_e}(x).

By the construction and the defining property of the Hasse diagram,

X_x = {y in Q : x<=y} UNION {u}.

Thus, for x,z in Q,

z in X_x IFF x<=z.

The source-cut family therefore represents the upward-closure sets of P, with the common extra vertex u.

## 2. Implicit graph representation size

The Hasse DAG has n vertices and h(P) cover edges. The augmented graph has n+2 vertices and h(P)+n+1 edges. Its graph storage is O(n+h(P)).

This stores the order implicitly: reachability in H(P) is exactly the poset relation. It does not store every pair (x,z) with x<=z.

No claim is made here about the cost of constructing H(P) from an arbitrary input encoding of P. The size statement concerns storage once the Hasse DAG is available.

## 3. Exact output-size lower bound for explicit extraction

Consider the n-element chain:

q1 < q2 < ... < qn.

Its Hasse DAG has exactly n-1 edges. For each i,

X_qi = {qi, q(i+1), ..., qn, u}.

Hence |X_qi| = n-i+1+1 = n-i+2, and the total number of vertex-memberships in the explicit family is

SUM_(i=1..n) |X_qi|
= SUM_(i=1..n) (n-i+2)
= n(n+1)/2 + n
= (n^2+3n)/2.

Therefore an algorithm that outputs every X_x explicitly as a list must write Ω(n^2) membership entries on this chain. This lower bound holds even though the Hasse DAG uses only O(n) edges.

The lower bound is an output-size bound. It does not imply that an implicit representation needs Ω(n^2) space, nor that an individual membership query needs Ω(n^2) time.

## 4. Straightforward explicit-extraction upper bound

A direct method runs a graph traversal from each x in Q in H(P), records every reachable y, and adds u to each resulting set.

There are n traversals. Each traversal takes O(n+h(P)) time using ordinary DFS or BFS. Thus the straightforward total traversal bound is

O(n(n+h(P))).

Writing the explicit output additionally costs Θ(S), where

S = SUM_(x in Q) |X_x|.

The direct method therefore has the bound O(n(n+h(P)) + S). This is an upper bound for a simple method, not a claim of optimality for every poset or every output representation.

For the chain, S=(n^2+3n)/2, so the output itself already forces quadratic time.

## 5. Single-membership query

For x,z in Q,

z in X_x IFF x<=z IFF there is a directed path from x to z in H(P).

Consequently, a single membership query is exactly a reachability query in the Hasse DAG. Without additional preprocessing, DFS/BFS gives an O(n+h(P)) upper bound for one query.

This audit does not establish a stronger query-time bound, a preprocessing-space tradeoff, or a dynamic update bound.

## 6. Complexity distinctions

The following quantities must remain separate:

1. **Implicit storage:** O(n+h(P)) for the Hasse DAG representation.
2. **Single membership query:** one poset-comparability / DAG-reachability query.
3. **Full explicit extraction:** output size S, which is Θ(n^2) on the chain.
4. **Straightforward full extraction algorithm:** O(n(n+h(P)) + S).

The fact that the number of comparable pairs can be Θ(n^2) does not imply that every Hasse DAG has Θ(n^2) edges. The chain is the counterexample: Θ(n^2) comparable pairs and only n-1 cover edges.

## 7. What is and is not established

**PROVED**
- Hasse-DAG storage is O(n+h(P)).
- Membership z in X_x is equivalent to x<=z.
- Explicitly listing all X_x requires Ω(n^2) output entries on the n-chain.
- The repeated-DFS method gives O(n(n+h(P)) + S) total time.

**NOT PROVED**
- A quadratic lower bound for every implicit representation.
- A lower bound for a single membership query matching the full-output lower bound.
- An optimal general algorithm for extracting all sets.
- Improved preprocessing/query tradeoffs.
- Efficient maintenance after edge deletion or repair after insertion.

No absence of a better algorithm is inferred from the explicit-output lower bound.

## 8. Governance

RESEARCH RESULTS ONLY.

This checkpoint is an internal complexity audit. It does not modify, extend, or promote the Frozen Core. It makes no uniqueness, universality, or general compressed-representation lower-bound claim.

