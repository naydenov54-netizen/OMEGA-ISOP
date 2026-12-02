OMEGA-ISOP

S3-C3 / C_R + T_R

AUDIT 5: GLOBAL MINIMALITY AND CATEGORY DEPENDENCE

AUDIT ID: S3-C3-A5-001
DATE: 2026-12-02
STATUS: RESEARCH ANALYSIS
CANONICAL STATUS: NOT ESTABLISHED

FROZEN CORE: UNCHANGED
VOLUME V: UNCHANGED
THEOREM REGISTRY: UNCHANGED
F.5 ADMINISTRATIVE CLOSURE RECORD 010: IN FORCE

NO CANONICAL PROMOTION.
NO ARCHITECTURAL MODIFICATION.

==================================================
1. OBJECTIVE AND SCOPE
==================================================

Audit 5 removes the fixed-# restriction used in the minimality conclusions of Audit 4.

The questions are:

1. Is the carrier pushout globally minimal among all strong amalgams?
2. Is the canonical apartness relation globally minimal?
3. Is the transitive-closure relation globally minimal?
4. Are strong amalgams unique up to isomorphism over the span?
5. In which category is the construction a genuine categorical pushout?
6. What are the exact necessary and sufficient conditions for the restricted universal mapping property?

All claims below concern the abstract class and axioms explicitly stated here. No claim is made that this class has been source-identified with the complete frozen S3-C3 theory.

==================================================
2. FIXED SETUP
==================================================

Let:

A <- C -> B

be an admissible span.

Structures have signature:

M = (S, #, R)

and satisfy:

A1: NOT(x # x)
A2: x # y IFF y # x
A3: x # y -> (x # z OR z # y), for every z

C_R: R(x,y) -> NOT(x # y)
T_R: R(x,y) AND R(y,z) -> R(x,z)

Embeddings are injective and preserve and reflect both # and R.

Identify the images of C, so that:

S_A INTERSECTION S_B = S_C.

Let the set pushout carrier be:

S_0 = S_A UNION_C S_B.

Define:

Q_X = S_X / ~_X

where:

x ~ y IFF NOT(x # y).

By A1-A3, ~ is an equivalence relation and:

x # y IFF [x] != [y].

Let:

Q_0 = Q_A UNION_(Q_C) Q_B

be the disjoint quotient pushout, with private quotient classes from A and B kept distinct.

Let pi_0: S_0 -> Q_0 be the quotient map.

Define canonical apartness:

x #_0 y IFF pi_0(x) != pi_0(y).

Let:

E = image(R_A) UNION image(R_B)

on S_0, and define:

R_0 = TC(E)

using positive finite paths of length at least one.

The canonical construction is:

P_0 = (S_0, #_0, R_0).

The Audit 4 results establish that P_0 is an admissible strong amalgam under the stated assumptions.

==================================================
3. THEOREM 1: GLOBAL MINIMALITY OF THE CARRIER CARDINALITY
==================================================

THEOREM 1.

The set pushout carrier S_0 has minimum possible cardinality among all strong amalgams of the given span.

PROOF.

Let D be any strong amalgam, with embeddings:

i_A: A -> D
i_B: B -> D

and:

i_A(A) INTERSECTION i_B(B) = i_A(C) = i_B(C).

The universal property of the set pushout gives a unique set map:

j: S_0 -> S_D

extending i_A and i_B.

We prove that j is injective.

If two elements originate in the same component, injectivity follows from injectivity of i_A or i_B.

Suppose a belongs to A and b belongs to B, and:

j(a) = j(b).

Then:

i_A(a) = i_B(b).

The strong intersection condition implies that this common image belongs to the image of C.

Since the embeddings are injective and agree on C, a and b represent the same element of the identified copy of C in S_0.

Thus j is injective.

Consequently:

|S_0| <= |S_D|.

The construction P_0 has carrier S_0 and is itself a strong amalgam.

Therefore the lower bound is attained.

STATUS: PROVED.

SCOPE:

This is minimum carrier cardinality.

It does not prove that the entire relational structure P_0 is a least object under relation inclusion or a categorical pushout in the full signature.

==================================================
4. THEOREM 2: GLOBAL MINIMALITY OF R ON THE PUSHOUT CARRIER
==================================================

THEOREM 2.

For every strong amalgam D, pull the relation R_D back along the canonical injective carrier map:

j: S_0 -> S_D.

Define:

R_j(x,y) IFF R_D(j(x),j(y)).

Then:

R_0 subset R_j.

PROOF.

Because the embeddings of A and B into D preserve R:

E subset R_j.

Because R_D is transitive, its pullback along a set map is transitive.

Thus R_j is a transitive relation on S_0 containing E.

By the least-transitive-extension theorem:

TC(E) subset R_j.

Therefore:

R_0 subset R_j.

STATUS: PROVED.

CONSEQUENCE:

The transitive-closure relation is globally least under relation inclusion after every strong amalgam is pulled back to the canonical set-pushout carrier.

This conclusion does not require the target apartness relation to equal #_0.

The C_R compatibility of R_0 with #_0 was established in Audit 4.

==================================================
5. COUNTEREXAMPLE: CANONICAL APARTNESS IS NOT GLOBALLY LEAST
==================================================

COUNTEREXAMPLE 1.

Let:

C = EMPTY
A = {a}
B = {b}

Let:

#_A = EMPTY
#_B = EMPTY
R_A = EMPTY
R_B = EMPTY.

Both A and B satisfy A1-A3, C_R and T_R.

The canonical quotient pushout has two quotient classes:

Q_0 = {[a], [b]}.

Therefore:

a #_0 b.

Now construct another strong amalgam D on the same carrier:

S_D = {a,b}
#_D = EMPTY
R_D = EMPTY.

The relation #_D satisfies A1-A3.

Both component embeddings preserve and reflect # and R.

Their images are disjoint, so the amalgam is strong.

But:

#_0 is not a subset of #_D.

Indeed:

(a,b) belongs to #_0

and:

(a,b) does not belong to #_D.

Therefore the canonical apartness relation is not globally least under relation inclusion.

In this example it is strictly larger than the alternative apartness relation.

STATUS: COUNTEREXAMPLE PROVED.

IMPORTANT:

This does not invalidate the canonical construction.

It establishes that strong amalgamation does not force private quotient classes from opposite sides to remain distinct.

==================================================
6. CLASSIFICATION OF POSSIBLE QUOTIENT IDENTIFICATIONS
==================================================

Let:

Q_A^priv = Q_A minus Q_C
Q_B^priv = Q_B minus Q_C.

In any strong amalgam D, the images of quotient classes from A and B may become equal in the quotient of D.

However, embeddings reflect apartness.

Therefore:

1. Two distinct quotient classes from Q_A cannot be identified in D.
2. Two distinct quotient classes from Q_B cannot be identified in D.
3. A private quotient class from A cannot be identified with a class in Q_C.
4. A private quotient class from B cannot be identified with a class in Q_C.
5. A private quotient class from A may be identified with a private quotient class from B.

Moreover, these cross-identifications form a partial matching between:

Q_A^priv and Q_B^priv.

Proof of the matching restriction:

If one A-class were identified with two distinct B-classes, transitivity of equivalence in D would identify those two B-classes, contradicting reflection of apartness by the B embedding.

The symmetric argument applies to two A-classes identified with one B-class.

Thus the possible quotient coarsenings are controlled by partial matchings between private quotient classes.

Each such partial matching can be used to construct an admissible apartness amalgam by taking the corresponding quotient equivalence classes and defining:

x # y IFF their resulting quotient classes differ.

This construction preserves and reflects # on A and B.

STATUS: PROVED UNDER THE STATED SETUP.

CONSEQUENCE:

The canonical quotient pushout is the choice with no additional private cross-identifications.

It is one strong amalgam, not the only possible quotient amalgam.

==================================================
7. NON-UNIQUENESS OF STRONG AMALGAMS
==================================================

THEOREM 3.

Strong amalgams are not generally unique up to isomorphism over A and B.

PROOF BY COUNTEREXAMPLE.

Use Counterexample 1.

The canonical amalgam P_0 has:

a #_0 b.

The alternative amalgam D has:

NOT(a #_D b).

Both have the same two-element carrier and empty R.

Both are strong amalgams.

An isomorphism over A and B must fix a and b.

It therefore cannot preserve and reflect apartness between them.

Hence no isomorphism over A and B exists.

STATUS: PROVED.

CONCLUSION:

Strong amalgamation does not imply uniqueness.

The uniqueness theorem from Audit 4 remains valid only under the fixed carrier-pushout and fixed-# conditions.

==================================================
8. NON-UNIQUENESS OF R EVEN AFTER QUOTIENT MERGING
==================================================

A further example shows that strong amalgams can differ in R as well.

Let:

C = EMPTY
A = {a}
B = {b}

with empty # and empty R in both components.

Take D_1 with:

#_D1 = EMPTY
R_D1 = EMPTY.

Take D_2 with:

#_D2 = EMPTY
R_D2 = {(a,b)}.

Both structures satisfy:

A1-A3
C_R
T_R.

The single edge (a,b) is transitive because there is no composable second edge requiring an additional pair.

Both component embeddings preserve and reflect the empty internal R-relations.

Both amalgams are strong.

But D_1 and D_2 are not isomorphic over A and B because their R-relations differ.

This example is consistent with Theorem 2:

R_0 = EMPTY

and:

R_0 subset R_D1
R_0 subset R_D2.

STATUS: PROVED.

==================================================
9. CATEGORY RESULT I: A GENUINE PUSHOUT AFTER FORGETTING APARTNESS
==================================================

Define the category TransRel:

Objects:
Sets equipped with a transitive binary relation.

Morphisms:
Functions preserving the binary relation.

No apartness relation is included in this category.

THEOREM 4.

The construction:

(S_0, R_0)

where:

S_0 = S_A UNION_C S_B
R_0 = TC(image(R_A) UNION image(R_B))

is a categorical pushout in TransRel.

PROOF.

Let D be any object of TransRel.

Suppose given relation-preserving maps:

f: A -> D
g: B -> D

such that:

f|C = g|C.

By the set-pushout property, there exists a unique function:

h: S_0 -> S_D

extending f and g.

We prove that h preserves R_0.

Suppose:

R_0(x,y).

Then there is a finite positive E-path:

x = x_0 -> x_1 -> ... -> x_n = y.

Every edge belongs to the image of R_A or R_B.

Because f and g preserve their component relations, the image of every edge is an R_D edge.

Because R_D is transitive, the image of the entire finite path gives:

R_D(h(x),h(y)).

Therefore h preserves R_0.

Uniqueness follows from uniqueness of the set-pushout map.

Thus the universal mapping property holds.

STATUS: PROVED.

IMPORTANT LIMIT:

This is a categorical pushout after forgetting apartness.

It does not establish a categorical pushout in the full signature containing both # and R.

==================================================
10. CATEGORY RESULT II: EXACT CONDITION FOR THE FULL-SIGNATURE HOMOMORPHISM PROPERTY
==================================================

Consider structures with both # and R.

Morphisms are functions preserving both positive relations:

x # y -> h(x) # h(y)

R(x,y) -> R(h(x),h(y)).

They are not required to reflect relations or be injective.

Let D satisfy A1-A3, C_R and T_R.

Let:

f: A -> D
g: B -> D

be compatible relation-preserving maps agreeing on C.

Let h be the unique set-pushout map.

R-PRESERVATION:

The map h always preserves R_0.

This follows from the transitivity argument in Theorem 4.

APARTNESS-PRESERVATION:

The map h preserves #_0 if and only if:

For every a in A and b in B:

pi_0(a) != pi_0(b)

implies:

f(a) #_D g(b).

PROOF OF NECESSITY:

If h preserves #_0 and pi_0(a) != pi_0(b), then:

a #_0 b.

Therefore:

h(a) #_D h(b).

By the definition of h:

f(a) #_D g(b).

PROOF OF SUFFICIENCY:

Pairs internal to A or internal to B preserve apartness because f and g preserve apartness.

Every remaining pair has one endpoint from A and one from B.

If that pair is apart in P_0, the stated cross-separation condition guarantees that its image is apart in D.

Thus h preserves #_0.

Therefore the condition is necessary and sufficient.

STATUS: PROVED.

CONCLUSION:

The full-signature construction has a unique induced homomorphism exactly for compatible cocones satisfying the cross-separation condition.

This is a restricted universal mapping property, not the unrestricted pushout property in the category of all structures and relation-preserving maps.

==================================================
11. EMBEDDING CATEGORY: STRONGER CONDITIONS
==================================================

If morphisms must be embeddings, preservation alone is insufficient.

For the induced map h to be an embedding, it must satisfy:

1. Injectivity of h.
2. Preservation and reflection of #.
3. Preservation and reflection of R.

The R-preservation direction follows from transitivity in D.

However, R-reflection requires:

R_D(h(x),h(y)) -> R_0(x,y)

for every x,y in S_0.

The apartness embedding condition requires:

x #_0 y IFF h(x) #_D h(y).

In particular, for cross-component pairs:

pi_0(a) != pi_0(b)

must be equivalent to:

f(a) #_D g(b).

Additionally, h must not identify distinct carrier elements that are non-apart in P_0.

These conditions are necessary and sufficient for the induced map to be an embedding.

They are not automatic consequences of strong amalgamation.

Therefore the canonical construction is not an unrestricted categorical pushout in the embedding category.

STATUS: PROVED AS A CHARACTERIZATION.

==================================================
12. GLOBAL MINIMALITY CLASSIFICATION
==================================================

The global conclusions are:

A. CARRIER:

Minimum cardinality among strong amalgams.

STATUS: PROVED.

B. R-RELATION:

Least transitive extension of the component relations after pullback to the set-pushout carrier.

STATUS: PROVED.

C. APARTNESS:

Not globally least under relation inclusion.

STATUS: DISPROVED BY COUNTEREXAMPLE.

D. ENTIRE STRUCTURE:

No global leastness theorem follows from the present results.

STATUS: NOT ESTABLISHED.

E. UNIQUENESS:

Strong amalgams need not be unique up to isomorphism over A and B.

STATUS: DISPROVED BY COUNTEREXAMPLE.

F. CATEGORY OF TRANSITIVE RELATIONS:

The construction is a genuine categorical pushout.

STATUS: PROVED.

G. FULL SIGNATURE, HOMOMORPHISMS:

The induced map exists uniquely for compatible cocones satisfying the exact cross-separation condition.

STATUS: PROVED UNDER THE STATED RESTRICTION.

H. FULL SIGNATURE, EMBEDDINGS:

The unrestricted pushout property is not established; the exact additional embedding conditions are stated in Section 11.

STATUS: CHARACTERIZED, NOT ESTABLISHED AS AN UNRESTRICTED PUSHOUT.

==================================================
13. IMPLICATIONS FOR CLASSIFICATION
==================================================

The distinction between the following constructions remains essential:

1. Set-theoretic carrier pushout.
2. Quotient pushout with no additional cross-identifications.
3. Strong amalgam.
4. Least transitive R-extension.
5. Categorical pushout in TransRel.
6. Restricted full-signature universal construction.
7. Unrestricted categorical pushout in the embedding category.

The present results establish:

- Existence of a strong amalgam.
- Minimum carrier cardinality.
- Global minimality of the generated R-relation under pullback.
- Failure of global minimality of apartness.
- Failure of uniqueness of strong amalgams.
- Categorical pushout after forgetting apartness.

They do not establish that the specific canonical construction used in the original classification is a categorical pushout in the full signature.

The previous conditional CLASS II classification must remain conditional on the precise definition of P_can.

No CLASS III obstruction is established by this audit.

==================================================
14. NEXT REQUIRED WORK
==================================================

AUDIT 6: QUOTIENT-IDENTIFICATION LATTICE AND AMALGAM CLASSIFICATION.

Investigate:

1. Formalize the partial-matching parameterization of quotient identifications.
2. Determine whether every admissible strong amalgam induces exactly one such partial matching.
3. Characterize all admissible R-extensions over each quotient matching.
4. Determine whether the family of strong amalgams admits a natural preorder or lattice structure.
5. Identify necessary and sufficient conditions for uniqueness of strong amalgamation.
6. Compare free amalgamation, least-R amalgamation and categorical pushout without conflating them.

All work remains conditional on the exact abstract signature and axioms stated in this record.

==================================================
15. GOVERNANCE
==================================================

RESEARCH RESULTS ONLY.

FROZEN CORE: UNCHANGED
VOLUME V: UNCHANGED
THEOREM REGISTRY: UNCHANGED
F.5 ADMINISTRATIVE CLOSURE RECORD 010: IN FORCE

NO CANONICAL PROMOTION.
NO ARCHITECTURAL MODIFICATION.
NO AUTOMATIC TRANSFER INTO S3-C3.

AUDIT 5 STATUS:

GLOBAL CARRIER MINIMALITY: PROVED.
GLOBAL R-MINIMALITY: PROVED.
GLOBAL APARTNESS MINIMALITY: DISPROVED.
GLOBAL UNIQUENESS: DISPROVED.
PUSHOUT IN TransRel: PROVED.
FULL-SIGNATURE RESTRICTED UNIVERSALITY: PROVED UNDER EXACT CONDITION.
UNRESTRICTED FULL-SIGNATURE PUSHOUT: NOT ESTABLISHED.

RESEARCH CONTINUES.

FROZEN CORE UNCHANGED.
VOLUME V UNCHANGED.
THEOREM REGISTRY UNCHANGED.
CANONICAL PROMOTION: NONE.
