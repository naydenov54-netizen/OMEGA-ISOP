# OMEGA-ISOP — S3-C3
## AUDIT 11: GENERALIZED SHARED-CORE AMALGAMATION
**Date:** 2026-12-03  
**Status:** RESEARCH RESULTS ONLY  
**Scope:** General shared core C with multiple quotient classes; no architectural modification.

---

## 1. Audit question

Do the path-decomposition lemma and quotient-identification classification remain valid when:
- C has more than one element;
- C occupies more than one equivalence class under ~;
- A and B contain several classes meeting C, as well as private classes;
- R-paths alternate between A and B through several distinct points of C?

The audit keeps the signature and axioms fixed:

A1: NOT(x # x)  
A2: x # y IFF y # x  
A3: x # y -> (x # z OR z # y), for every z

x ~ y IFF NOT(x # y)

C_R: R(x,y) -> NOT(x # y)

T_R: R(x,y) AND R(y,z) -> R(x,z)

Embeddings preserve and reflect both # and R. The span is A <- C -> B, with the usual set pushout carrier S0 = A UNION_C B.

## 2. Generalized path-decomposition lemma

Assume:
1. R_A and R_B are transitive;
2. their restrictions to C agree exactly:
   R_A INTERSECTION (C x C) = R_C = R_B INTERSECTION (C x C);
3. the carrier intersection in the set pushout is exactly C.

Let E = image(R_A) UNION image(R_B), and let R0 = TC(E), where TC uses paths of positive length and does not add reflexive pairs automatically.

Then:

R0 INTERSECTION (A x A) = R_A

R0 INTERSECTION (B x B) = R_B

### Proof

The inclusions R_A SUBSET R0 and R_B SUBSET R0 are immediate.

For the reverse inclusion on A, take (a,a') in R0 with a,a' in A. There is a finite directed E-path from a to a'. Decompose the path into maximal consecutive segments whose edges come from A or from B. Whenever a B-segment is entered from an A-segment and later exits to an A-segment, both transition vertices belong to A INTERSECTION B = C. If the entire path is a B-path, its endpoints are in A INTERSECTION B = C as well.

Each such B-segment has endpoints c,d in C. By transitivity of R_B, the segment implies R_B(c,d). Agreement on C gives R_C(c,d), hence R_A(c,d). Replace that B-segment by the corresponding A-edge. After finitely many replacements, there is an R_A-path from a to a'. Transitivity of R_A yields R_A(a,a').

The B case is symmetric.

The proof does not depend on |C|, on the number of ~-classes represented in C, or on how many times a path switches sides. It depends on exact agreement of the induced R-relation on C and on A INTERSECTION B = C.

**Result:** The path-decomposition lemma generalizes to arbitrary shared cores under the stated hypotheses.

## 3. Quotient-identification classification with a multi-class core

Let Q_A=A/~ and Q_B=B/~. A quotient class is called C-anchored if it intersects the image of C; otherwise it is private.

The embeddings of C into A and B identify corresponding C-anchored quotient classes. Because the embeddings reflect #, distinct quotient classes on either one side cannot be merged in an amalgam.

Consequently, any strong amalgam induces:
- the fixed identifications between C-anchored classes prescribed by C;
- no identification between two distinct A-classes;
- no identification between two distinct B-classes;
- an optional identification between a private A-class and a private B-class.

The optional cross-identifications form a partial matching

m: Q_A^priv ⇀ Q_B^priv.

No private class can be matched to a C-anchored class: that would identify two distinct quotient classes from the side containing the private class, contradicting reflection of #.

Conversely, any partial matching of private quotient classes defines a quotient partition on the generated carrier, provided the fixed C-anchored identifications are respected. The induced apartness is inequality of these quotient blocks.

Thus the multi-class shared core does not change the matching parameter. It adds a fixed family of anchored blocks, while the free identification choices remain exactly a partial matching between private quotient classes.

## 4. Generated strong amalgams

For a fixed compatible matching m, let #_m be inequality of the resulting quotient blocks and let

E = image(R_A) UNION image(R_B).

A relation T on the generated carrier is an admissible R-extension exactly when:

R1: E SUBSET T  
R2: T is transitive  
R3: T(x,y) -> NOT(x #_m y)  
R4: T INTERSECTION (A x A) = R_A  
R5: T INTERSECTION (B x B) = R_B

The least candidate is T0 = TC(E).

By the generalized path-decomposition lemma, R4 and R5 hold for T0. Since the source R-relations already satisfy C_R and every source R-pair lies within a quotient block, R3 holds for T0 whenever the quotient partition is formed by the compatible matching described above. Every admissible T contains T0 by transitivity.

Therefore, for a compatible matching m, T0 is the least admissible R-extension. Any additional admissible R-pairs remain optional subject to R2–R5.

This preserves the established distinction:
- matching determines the quotient-identification component;
- matching does not generally determine the full R-extension;
- least-R extension is TC(E), not the only possible extension.

## 5. Multi-class core obstruction review

The critical potential failure was a path that leaves A through one C-class and returns through another C-class. Such a path does not create an illicit A-pair: its B-segment has endpoints c,d in C, and exact agreement of R_A and R_B on C transfers that endpoint pair back into R_A.

If R_A and R_B merely agree on some selected generators but not on the full induced relation on C, the lemma is not licensed. Exact equality of restrictions is essential.

If A INTERSECTION B contains points beyond the identified image of C, the segment decomposition also fails in this form. The set-pushout carrier condition is essential.

No new assumption of reflexivity, symmetry, or antisymmetry of R is introduced. Cycles and loops remain permitted when consistent with C_R and the other constraints.

## 6. Computational spot-check

A deterministic pseudorandom finite test was run with seed 20261203.

Carrier pattern:
A = {0,1,2,3,4,5}  
B = {2,3,4,5,6,7}  
C = {2,3,4,5}

For each generated sample:
1. a partition of C was selected, allowing multiple shared quotient classes;
2. partitions of A and B extended that common partition;
3. transitive R_A and R_B relations were generated inside their respective quotient blocks;
4. samples were retained only when R_A and R_B agreed exactly on C x C;
5. R0 = TC(R_A UNION R_B) was computed;
6. both reflection equalities and quotient-block compatibility (C_R) were checked.

**Accepted samples:** 714  
**Path-reflection failures:** 0  
**C_R failures:** 0

This is a finite randomized spot-check, not an exhaustive enumeration and not a proof. It tests the least-R closure with the C-induced quotient identifications. It does not exhaust all partial matchings or all admissible optional R-extensions.

## 7. Audit verdict

**AUDIT 11: PASS WITH FORMAL SCOPE CONDITIONS.**

Established at the mathematical level:
1. The path-decomposition lemma holds for arbitrary shared C, including multiple C quotient classes.
2. The quotient-identification parameter remains a partial matching between private quotient classes; C-anchored classes are fixed.
3. For each compatible matching, TC(E) remains the least admissible R-extension.
4. The proof requires exact agreement of R_A and R_B on C x C and the set-pushout intersection condition A INTERSECTION B = C.

Not established by this audit:
- unrestricted categorical pushout in the full signature (S,#,R);
- a new exhaustive model check over every larger finite carrier and every matching;
- algorithmic decidability for arbitrary infinite structures;
- complete classification of arbitrary, non-generated amalgams with external elements.

## 8. Governance

RESEARCH RESULTS ONLY.

No canonical promotion.  
No change to Frozen Core.  
No change to Volume V.  
No change to Theorem Registry.  
No change to F.5 administrative closure record 010.  
No automatic transfer.

---
End of AUDIT 11.
