# OMEGA-ISOP AUDIT 52
## BITSET DYNAMIC PROGRAMMING FOR HASSE REACHABILITY

**Date:** 2026-12-04  
**Status:** RESEARCH RESULTS ONLY  
**Scope:** Internal finite-DAG mathematics only. No Frozen Core modification.

---

## 1. Construction and target

Let P=(Q,<=) be a finite poset, |Q|=n, and let H(P) be its Hasse DAG oriented from smaller to larger elements. As in AUDIT 49-51, add u, add x->u for every x in Q, add v and e=(u,v), and delete e.

For x in Q,

X_x = Reach_{G-e}(x)
    = {z in Q : x<=z} UNION {u}.

It is enough to compute the reachability set R[x] in H(P), where

R[x] = {z in Q : there is a directed path from x to z}.

The zero-length path is included, so x IN R[x].

## 2. Reverse-topological bitset recurrence

Fix a topological ordering of H(P). Represent each R[x] by an n-bit vector.

Process vertices in reverse topological order. Initialize R[x] to the singleton {x}. For every outgoing edge x->y, perform

R[x] = R[x] UNION R[y].

At the time x is processed, every out-neighbor y has already been processed, because the ordering is topological and y occurs after x. Thus every R[y] is already exact.

After all outgoing edges of x have been processed, R[x] is exactly the set of vertices reachable from x.

Finally,

X_x = R[x] UNION {u}.

This computes all source-cut sets exactly.

## 3. Correctness proof

We prove the recurrence by reverse-topological induction.

Assume all vertices later than x in the topological order have correct reachability bitsets. Every nontrivial directed path starting at x begins with some outgoing edge x->y, followed by a path starting at y.

By the induction hypothesis, R[y] contains exactly the vertices reachable from y. Therefore the union over all outgoing neighbors y of R[y], together with x itself for the zero-length path, contains exactly every vertex reachable from x.

No other vertex can be added: every member of R[y] is reached from y, and the edge x->y followed by that path gives a path from x.

Hence the computed R[x] is exact. The induction begins at sinks, for which R[x]={x}. Therefore all computed bitsets are exact.

## 4. Word-RAM complexity

Let w be the machine-word width in bits and let L=ceil(n/w), the number of words per bitset.

- Each vertex stores L words.
- Initializing all singleton bitsets costs O(nL) word operations in a straightforward implementation.
- Each Hasse edge causes one bitwise OR of L words, costing O(L).
- The total recurrence cost is O((n+h(P))L) word operations.
- The bitset storage is O(nL) words.

Thus the preprocessing bounds are:

Time: O((n+h(P))*ceil(n/w)) word operations.
Space: O(n*ceil(n/w)) words.

These are word-RAM bounds for the stated bitset implementation. They are not unit-cost bounds for arbitrary-size mathematical sets.

## 5. Query and output costs

After preprocessing, a membership query z IN X_x is answered by testing the bit for z in R[x]. This takes O(1) word operations when the bitset is stored in addressable machine words. Membership of u is always true.

If all X_x must be emitted explicitly, the output still contains

S = SUM_(x IN Q) |X_x|

memberships. Any explicit-output algorithm requires Ω(S) output work.

The bitset computation does not remove this output-size lower bound. On an n-element chain, S=(n^2+3n)/2, as established in AUDIT 51.

A straightforward explicit listing can scan the L words of each row and enumerate its set bits. Its additional cost is O(nL+S) word operations under the usual word-RAM bitset model. Therefore a bound for computing and explicitly listing all sets is

O((n+h(P))L + S)

word operations, with O(nL) words of stored bitsets.

## 6. Comparison with repeated traversal

AUDIT 51 gave the straightforward repeated-DFS/BFS bound O(n(n+h(P)) + S).

The bitset dynamic program gives O((n+h(P))*ceil(n/w) + S) word operations and O(n*ceil(n/w)) words of storage.

For sparse Hasse DAGs, this can reduce the computation factor by approximately the machine-word width relative to repeated full traversals, subject to the word-RAM model and bitset implementation.

This is an algorithmic upper bound, not a proof that it is optimal. If h(P)=Theta(n^2), the recurrence itself can still require O(n^3/w) word operations.

## 7. What is and is not established

**PROVED**
- The reverse-topological recurrence computes every Hasse-DAG reachability set exactly.
- The resulting X_x sets are exactly R[x] UNION {u}.
- The stated word-RAM preprocessing time is O((n+h(P))*ceil(n/w)).
- The stored bitsets use O(n*ceil(n/w)) words.
- After preprocessing, one membership query takes O(1) word operations.
- Explicit output still costs at least Ω(S).

**NOT PROVED**
- Optimality of the bitset recurrence.
- A lower bound matching its preprocessing time or memory.
- A subquadratic explicit-output bound when S=Theta(n^2).
- Efficient maintenance after edge deletion or insertion.
- Any improvement for arbitrary compressed representations beyond this specific bitset structure.

## 8. Governance

RESEARCH RESULTS ONLY.

This is an algorithmic representation of the already-defined reachability sets. It does not modify, extend, or promote the Frozen Core. No uniqueness or universality claim is made.
