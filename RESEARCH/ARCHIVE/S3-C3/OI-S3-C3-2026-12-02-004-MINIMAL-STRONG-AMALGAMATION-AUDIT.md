OMEGA-ISOP

S3-C3 / C_R + T_R

AUDIT 4: MINIMAL STRONG AMALGAMATION VS FREE AMALGAMATION

AUDIT ID: S3-C3-A4-001
DATE: 2026-12-02
STATUS: RESEARCH ANALYSIS
CANONICAL STATUS: NOT ESTABLISHED

FROZEN CORE: UNCHANGED
VOLUME V: UNCHANGED
THEOREM REGISTRY: UNCHANGED
F.5 ADMINISTRATIVE CLOSURE RECORD 010: IN FORCE

NO CANONICAL PROMOTION.
NO ARCHITECTURAL MODIFICATION.

--------------------------------------------------
1. OBJECTIVE
--------------------------------------------------

Investigate the exact minimality properties of the strong amalgamation construction:

R_P = TC(E)

where:

E = image(R_A) UNION image(R_B)

The investigation distinguishes:

M1. Minimality of R_P as a transitive relation.
M2. Minimality among admissible R-extensions.
M3. Minimality of the entire amalgamating structure.
M4. Uniqueness under minimality.
M5. Restricted categorical universality.

These are separate mathematical claims.

--------------------------------------------------
2. EXACT ASSUMPTIONS
--------------------------------------------------

Let:

A <- C -> B

be an admissible span in the class K defined by:

M = (S, #, R)

with axioms:

A1: NOT(x # x)
A2: x # y IFF y # x
A3: x # y -> (x # z OR z # y), for every z

C_R: R(x,y) -> NOT(x # y)
T_R: R(x,y) AND R(y,z) -> R(x,z)

Embeddings preserve and reflect both relations.

Let the carrier of the strong amalgam be:

S_P = S_A UNION_C S_B

Let:

E = image(R_A) UNION image(R_B)

Define:

R_P = TC(E)

where TC denotes positive transitive closure, consisting of all pairs connected by a finite directed path of positive length.

--------------------------------------------------
3. THEOREM A: LEAST TRANSITIVE EXTENSION
--------------------------------------------------

THEOREM A.

Under the assumptions above, R_P = TC(E) is the least transitive binary relation on S_P containing E.

FORMAL CONCLUSION:

1. E is a subset of R_P.
2. R_P is transitive.
3. For every transitive binary relation T on S_P:

E subset T -> R_P subset T.

PROOF:

Part 1.

Every edge in E is a path of length one.

Therefore:

E subset TC(E).

Part 2.

Suppose:

(x,y) belongs to TC(E)

and:

(y,z) belongs to TC(E).

Then there exists a finite positive E-path from x to y and another finite positive E-path from y to z.

Concatenating the paths produces a finite positive E-path from x to z.

Therefore:

(x,z) belongs to TC(E).

Hence R_P is transitive.

Part 3.

Let T be any transitive relation satisfying:

E subset T.

Consider any pair:

(x,y) belongs to TC(E).

There exists a finite path:

x = x_0 -> x_1 -> ... -> x_n = y

where n >= 1 and every edge belongs to E.

Since E subset T, every edge belongs to T.

Repeated application of transitivity gives:

T(x,y).

Consequently:

TC(E) subset T.

Therefore:

R_P is the least transitive relation containing E.

STATUS: PROVED.

--------------------------------------------------
4. THEOREM B: LEAST ADMISSIBLE R-EXTENSION
--------------------------------------------------

THEOREM B.

Under the same assumptions, R_P is the least admissible R-extension on the fixed carrier S_P, provided admissibility means satisfying C_R and T_R while keeping the existing # relation fixed.

FORMAL CONCLUSION:

For every relation T on S_P satisfying:

E subset T
T is transitive
T(x,y) -> NOT(x #_P y)

we have:

R_P subset T.

PROOF:

By Theorem A:

E subset T and transitivity of T imply:

TC(E) subset T.

Therefore:

R_P subset T.

It remains to verify that R_P itself satisfies C_R.

Every edge in E originates in either A or B.

Since both structures satisfy C_R, every edge:

(x,y) in E

satisfies:

NOT(x #_P y).

Equivalently:

[x] = [y]

in the quotient carrier.

For any finite E-path:

x = x_0 -> x_1 -> ... -> x_n = y

every consecutive pair belongs to the same quotient class.

By transitivity of equality of quotient classes:

[x] = [y].

Therefore:

NOT(x #_P y).

Hence R_P satisfies C_R.

Together with Theorem A, R_P is the least admissible R-extension.

STATUS: PROVED.

SCOPE RESTRICTION:

The minimality is relative to the fixed carrier and fixed # relation.

It does not establish minimality when the carrier or # relation is allowed to change.

--------------------------------------------------
5. THEOREM C: NO STRONG AMALGAM CAN CONTAIN FEWER R-PAIRS
--------------------------------------------------

THEOREM C.

Fix the carrier pushout and its # relation.

Every strong amalgam P' extending the images of A and B and satisfying T_R must satisfy:

R_P subset R_P'.

PROOF:

Because P' extends A and B:

E subset R_P'.

Because P' satisfies T_R:

R_P' is transitive.

By Theorem A:

TC(E) subset R_P'.

Since:

R_P = TC(E),

we obtain:

R_P subset R_P'.

Therefore no admissible transitive extension on the fixed carrier can contain fewer R-pairs than the construction.

STATUS: PROVED.

IMPORTANT:

This is minimality of the R-relation.

It is not a proof of global minimality of the entire structure.

--------------------------------------------------
6. BOUNDARY CASES
--------------------------------------------------

CASE 1: E IS EMPTY.

Then:

TC(E) = EMPTY.

The least transitive extension is the empty relation.

No additional R-pairs are required.

CASE 2: E IS ALREADY TRANSITIVE.

Then:

TC(E) = E.

No additional R-pairs are required.

CASE 3: E CONTAINS A TWO-EDGE CHAIN.

Suppose:

R_A(x,c)
R_B(c,y)

Then:

R_P(x,y).

This pair is mandatory in every transitive extension containing E.

CASE 4: E CONTAINS A DIRECTED CYCLE.

The construction permits cycles because T_R does not imply antisymmetry or irreflexivity.

For example:

R(x,y) AND R(y,x)

implies:

R(x,x).

This is permitted under the present axioms.

CASE 5: R-RELATIONS INSIDE ONE QUOTIENT CLASS.

All paths remain inside their original quotient class.

Consequently C_R remains satisfied.

No additional restriction on path length is required.

--------------------------------------------------
7. THEOREM D: UNIQUENESS UNDER MINIMALITY
--------------------------------------------------

THEOREM D.

Fix:

1. The carrier S_P.
2. The relation #_P.
3. The embeddings of A and B.
4. The requirement that R_P is transitive.
5. The requirement that R_P contains E.
6. Minimality under relation inclusion.

Then the resulting relation is unique.

PROOF:

Suppose T_1 and T_2 are both minimal transitive extensions of E.

By Theorem A:

TC(E) subset T_1
and:
TC(E) subset T_2.

Since TC(E) itself is a transitive extension of E, minimality implies:

T_1 = TC(E)
and:
T_2 = TC(E).

Therefore:

T_1 = T_2.

STATUS: PROVED.

STRONGER CONSEQUENCE:

On the fixed carrier and fixed # relation, the minimally generated amalgam is unique as a relational structure.

This is uniqueness under the specified construction and minimality condition.

It does not establish uniqueness among all possible strong amalgams with different carriers or different identifications.

--------------------------------------------------
8. ISOMORPHISM OVER A AND B
--------------------------------------------------

Consider two constructions P_1 and P_2 obtained from the same admissible span.

Assume both use:

The same carrier pushout.
The same quotient-based # relation.
The least transitive extension of E.

Then:

R_P1 = R_P2 = TC(E).

The identity map on the carrier is an isomorphism:

f: P_1 -> P_2

and fixes the images of A and B.

Therefore:

The minimal amalgam is unique up to isomorphism over A and B under the fixed-pushout construction.

STATUS: PROVED.

QUALIFICATION:

This does not prove that every strong amalgam is isomorphic to the minimal one.

Larger transitive extensions may exist.

--------------------------------------------------
9. RESTRICTED CATEGORICAL UNIVERSALITY
--------------------------------------------------

A categorical pushout requires more than strong amalgamation.

It requires a universal mapping property.

The present construction does not automatically satisfy that property in the category whose morphisms are embeddings.

REASON:

An arbitrary compatible pair of embeddings:

f: A -> D
g: B -> D

may identify elements or quotient classes originating from different sides.

The induced map from the carrier pushout may then fail to preserve #.

Therefore the usual embedding category does not automatically admit this construction as a categorical pushout.

However, a restricted universal property can be established.

Define compatible cocones to be pairs of structure-preserving maps:

f: A -> D
g: B -> D

such that:

f|C = g|C

and satisfying the cross-separation condition:

For every a in A and b in B:

[a] != [b] in Q_P

implies:

f(a) #_D g(b).

Assume D satisfies A1-A3, C_R and T_R.

Then the induced set map:

h: S_P -> S_D

is a structure-preserving map.

For #:

Relations internal to A and B are preserved because f and g are structure-preserving.

Cross-relations are preserved by the cross-separation condition.

For R:

Every edge in E is preserved by f and g.

Since R_D is transitive, every finite E-path is mapped to an R_D pair.

Thus:

R_P(x,y) -> R_D(h(x),h(y)).

The induced map h is unique because S_P is generated by the images of A and B.

Therefore the construction satisfies the universal property for this restricted class of compatible cocones.

STATUS: PROVED UNDER THE STATED RESTRICTION.

IMPORTANT DISTINCTION:

This is a restricted universal property.

It is not a categorical pushout in the unrestricted category of embeddings.

--------------------------------------------------
10. ADDITIONAL CONSTRAINTS THAT CAN CHANGE THE RESULT
--------------------------------------------------

The present proof depends on the exact axiom set.

Adding additional axioms may change the admissible extension problem.

Examples:

A. Antisymmetry:

R(x,y) AND R(y,x) -> x = y.

B. Irreflexivity:

NOT R(x,x).

C. Acyclicity.

D. Additional compatibility conditions between R and #.

These constraints may invalidate the existence of an admissible transitive extension generated by TC(E).

Example:

Suppose:

R_A(x,c)
R_B(c,x)

where x and c are distinct elements in the amalgam carrier.

Transitive closure forces:

R_P(x,x).

This violates irreflexivity.

Therefore the current least-extension theorem cannot be transferred unchanged to a theory containing irreflexivity.

The present theory does not contain that axiom.

No such additional restriction may be silently imported.

--------------------------------------------------
11. CLASSIFICATION AFTER AUDIT 4
--------------------------------------------------

RESULT 1:

TC(E) is the least transitive extension.

STATUS: PROVED.

RESULT 2:

TC(E) is the least admissible R-extension on the fixed carrier and fixed # relation.

STATUS: PROVED.

RESULT 3:

No strong amalgam on that fixed carrier and with that fixed # relation can contain fewer R-pairs.

STATUS: PROVED.

RESULT 4:

The minimal R-extension is unique.

STATUS: PROVED.

RESULT 5:

The entire minimal amalgam is unique up to isomorphism over A and B under the fixed carrier-pushout construction.

STATUS: PROVED.

RESULT 6:

Unrestricted categorical pushout in the embedding category.

STATUS: NOT ESTABLISHED.

RESULT 7:

Restricted universal property under the explicit cross-separation condition.

STATUS: PROVED UNDER THE STATED RESTRICTION.

RESULT 8:

Global minimality among all possible strong amalgams with arbitrary carriers and identifications.

STATUS: NOT ESTABLISHED.

--------------------------------------------------
12. GOVERNANCE
--------------------------------------------------

All results remain RESEARCH RESULTS ONLY.

FROZEN CORE: UNCHANGED
VOLUME V: UNCHANGED
THEOREM REGISTRY: UNCHANGED
F.5 ADMINISTRATIVE CLOSURE RECORD 010: IN FORCE

NO CANONICAL PROMOTION.
NO ARCHITECTURAL MODIFICATION.
NO AUTOMATIC TRANSFER INTO S3-C3.

NEXT RECOMMENDED INVESTIGATION:

AUDIT 5: GLOBAL MINIMALITY AND CATEGORY DEPENDENCE.

Investigate:

1. Whether a smaller carrier can produce a strong amalgam under the same embeddings.
2. Whether alternative quotient identifications can produce non-isomorphic strong amalgams.
3. Whether a natural category of homomorphisms makes the construction a genuine pushout.
4. Whether the restricted universal property can be characterized by necessary and sufficient conditions.
5. Whether the classification CLASS II remains invariant under alternative precise definitions of the canonical construction.

FINAL STATUS:

AUDIT 4: COMPLETED AT THE LEVEL OF THE STATED THEOREMS.

RESEARCH CONTINUES.

FROZEN CORE UNCHANGED.
VOLUME V UNCHANGED.
THEOREM REGISTRY UNCHANGED.
CANONICAL PROMOTION: NONE.
