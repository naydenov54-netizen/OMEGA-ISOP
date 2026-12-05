# OMEGA-ISOP AUDIT 50
## HASSE DAG: IMPLICIT ORDER REPRESENTATION AND WORST-CASE SIZE
### RESEARCH RESULTS ONLY

Date: 2026-12-04

Status: RESEARCH RESULTS ONLY. Frozen Core unchanged.

## 1. Scope and model

Let P=(Q, <=) be a finite poset with n=|Q|.

A Hasse DAG H(P) has vertex set Q and an edge x->y exactly when y covers x:
x<y and there is no z with x<z<y.

The reachability relation of H(P), including zero-length paths, is exactly <=.

This audit asks whether the source-cut family from AUDIT 49 can be represented implicitly by a DAG without storing every comparable pair.

The representation model in the lower-bound statement is explicitly restricted to a DAG whose vertex set is Q and whose reachability relation must equal the given poset order. Auxiliary vertices and non-DAG encodings are outside that lower-bound claim.

## 2. Exact implicit representation

THEOREM 1.

For every finite poset P=(Q,<=), construct G by:
- taking its Hasse DAG H(P);
- adding a new vertex u;
- adding an edge x->u for every x IN Q;
- adding a new vertex v and the edge e=(u,v).

Then G is a finite DAG. For G_e=G-e and every x IN Q:

X_x = Reach_{G_e}(x)
    = {y IN Q : x<=y} UNION {u}.

Consequently, for all x,y IN Q:

X_y SUBSET X_x IFF x<=y.

Thus the complete source-cut family is represented implicitly by the Hasse edges plus the n edges into u. The transitive closure need not be materialized.

PROOF.

The Hasse DAG is acyclic because every edge strictly increases the poset order. All added edges point from Q to u and then from u to v, so G is acyclic.

Deleting e leaves H(P) and the edges x->u. Reachability from x within Q is exactly the order relation <=, by the defining property of the Hasse diagram. Every x reaches u directly. No vertex outside Q UNION {u} is reachable from x in G_e. Hence the displayed formula for X_x holds.

The inclusion equivalence follows:
- if x<=y, transitivity gives every z>=y also z>=x, so X_y SUBSET X_x;
- if X_y SUBSET X_x, then y IN X_y implies y IN X_x, hence x<=y.

QED.

## 3. Size: a genuine compression in some instances

Let h(P) be the number of cover relations, equivalently the number of edges in H(P).

The implicit graph construction uses:
- n+2 vertices;
- h(P)+n+1 edges.

It does not store the potentially much larger set of all comparable pairs.

Example: for an n-element chain,
h(P)=n-1,
while the number of strict comparable pairs is n(n-1)/2.

Therefore the Hasse-DAG representation is linear in n for a chain, whereas explicit storage of all strict comparable pairs is quadratic.

This is a concrete compression result for this representation model and this input family.

## 4. Worst-case obstruction

THEOREM 2.

There are n-element posets whose Hasse DAG has Theta(n^2) edges. Moreover, in the model where the representing DAG has exactly the poset elements as vertices and its reachability relation must equal the poset order, every exact DAG representation must contain every cover edge directly.

PROOF.

Let n=2k. Partition Q into L and U, each of size k. Define x<y for every x IN L and y IN U, and no other strict comparisons.

This is a valid height-two poset. Every one of the k^2 relations x<y is a cover relation, since there is no element strictly between a lower element and an upper element.

In any DAG on exactly Q whose reachability relation equals this poset, a cover relation x<y cannot be represented by a path of length at least two: an internal vertex z would imply x<z<y, contradicting that y covers x. Therefore the direct edge x->y is mandatory.

There are k^2=n^2/4 such edges. The Hasse DAG itself attains this bound up to the exact count, proving a quadratic worst case.

QED.

## 5. What this does and does not establish

PROVEN:
- Hasse DAGs give an exact implicit representation of the poset order.
- The AUDIT 49 source-cut construction can use this representation without materializing the transitive closure.
- Some families, such as chains, admit linear-size Hasse representations despite quadratic-size transitive closures.
- In the no-auxiliary-vertices DAG model, worst-case representation size is quadratic.

NOT PROVEN:
- A quadratic lower bound for representations that may use auxiliary vertices.
- A lower bound for arbitrary compressed data structures or non-DAG encodings.
- Output-sensitive enumeration of all X_x.
- Fast reachability queries, fast construction, or efficient dynamic maintenance.
- Any universal subquadratic representation bound.

Important distinction: storing the Hasse DAG is compact relative to explicit transitive closure when h(P) is small. It is not a guarantee that h(P) is small.

## 6. Consequence for OMEGA-ISOP

The arbitrary-poset realization from AUDIT 49 does not block implicit representation. It shows that the represented order structure can be fully general. The Hasse DAG supplies an exact representation whose size is governed by the number of cover relations, not by the number of all comparable pairs.

The remaining algorithmic question is separate: how to answer or enumerate the required source-cut outputs from this implicit representation with controlled time and memory.

## 7. Governance

RESEARCH RESULTS ONLY.
Frozen Core unchanged.
No uniqueness or universality claim is made.
The quadratic lower bound applies only to the explicitly stated no-auxiliary-vertices DAG model.
