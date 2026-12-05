# OMEGA-ISOP AUDIT 49
## ARBITRARY POSET REALIZATION OF SOURCE CUTS
### RESEARCH RESULTS ONLY

Date: 2026-12-04

Status: RESEARCH RESULTS ONLY. No Frozen Core change.

## 1. Scope

This audit studies the order structure of the source cut sets from AUDIT 47-48.

Let G=(V,E) be a finite DAG, let e=(u,v) be an edge, and let G_e=G-e. Define

A = Anc_G(u)

and, for every a in A,

X_a = Reach_{G_e}(a).

AUDIT 48 established:

X_b SUBSET X_a  IFF  a Reach_{G_e} b, for all a,b IN A.

The question here is whether the inclusion family {X_a : a IN A} has a universal simple order structure that could support a general hierarchical compression.

## 2. Main theorem: arbitrary finite posets occur

THEOREM.

For every finite partially ordered set (P, <=_P), there exists a finite DAG G and an edge e=(u,v) such that, for the source cut sets X_a defined above, the map

f : P -> {X_a : a IN A}
f(x) = X_x

is injective and satisfies

x <=_P y  IFF  X_y SUBSET X_x.

Thus the inclusion order of the source cut sets can realize the order dual of every finite poset.

## 3. Construction

Let H be the Hasse DAG of P, with an edge x->y whenever y covers x in P. Its reachability relation is exactly <=_P.

Add two new vertices u and v, not in P.

Construct G by taking:
- all vertices and edges of H;
- an edge x->u for every x IN P;
- the single additional edge e=(u,v).

There are no other edges incident out of v.

This graph is a finite DAG: H is acyclic, all added edges from P point to the new sink-side vertex u, and e points from u to the new vertex v.

For this graph:

A = Anc_G(u) = P UNION {u}.

After deleting e, the graph G_e consists of H together with all edges x->u. For x IN P, the vertices reachable from x are exactly the elements y IN P with x <=_P y, together with u. Therefore

X_x = {y IN P : x <=_P y} UNION {u}.

Also X_u={u}.

For x,y IN P:

X_y SUBSET X_x
IFF every z with y <=_P z also satisfies x <=_P z
IFF x <=_P y.

The last equivalence can also be checked directly:
- if x <=_P y, transitivity gives X_y SUBSET X_x;
- if X_y SUBSET X_x, then y IN X_y implies y IN X_x, hence x <=_P y.

Distinct elements give distinct sets, because X_y SUBSET X_x and X_x SUBSET X_y together imply x=y by antisymmetry.

This proves the theorem.

## 4. Consequences

1. The source cut-set inclusion family is not universally laminar. This is consistent with the explicit non-laminar example in AUDIT 48.

2. There is no universal bound on the width of this inclusion poset that is independent of the input DAG. For any positive integer k, choose a k-element antichain as P. Its corresponding source cut sets are pairwise incomparable.

3. More generally, no algorithmic strategy that assumes a fixed restricted class of inclusion posets (for example, chains, laminar families, or bounded-width posets with a universal width bound) can be correct for all finite DAG inputs without additional hypotheses.

4. The result is a structural obstruction, not a computational lower bound. It does not prove that every exact shared representation must be large, nor that all compressed representations or all algorithms require separate reachability traversals.

5. The theorem does not provide an efficient construction of all X_a as explicit vertex sets. It only characterizes the range of possible order structures.

## 5. Relation to previous audits

- AUDIT 47 remains valid: the shared-cut identity is exact.
- AUDIT 48 remains valid: distinct source vertices in A have distinct reachable sets, and inclusion is equivalent to reverse reachability.
- This audit strengthens the structural interpretation: the inclusion poset can be as general as an arbitrary finite poset, up to order duality.
- No earlier checkpoint is modified.

## 6. Proven / not proven

PROVEN:
- Every finite poset can be realized, up to order duality, as the inclusion order of source cut sets for a finite DAG and one deleted edge.
- The width of these inclusion posets is unbounded over the class of finite DAG inputs.

NOT PROVEN:
- Any lower bound on the size of all possible compressed representations.
- Any lower bound requiring one full reachability traversal per source.
- Any impossibility result for shared computation, indexing, or output-sensitive enumeration.
- Any improved complexity bound for constructing or maintaining the exact family of source cut sets.

## 7. Governance

RESEARCH RESULTS ONLY.

Frozen Core unchanged.
No uniqueness or universality claim is made.
No algorithmic efficiency claim is made.
