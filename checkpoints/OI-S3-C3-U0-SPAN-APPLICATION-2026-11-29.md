# OMEGA-ISOP — S3-C3 U0 SPAN APPLICATION AUDIT

**Record ID:** OI-S3-C3-U0-SPAN-APPLICATION-2026-11-29  
**Date:** 2026-11-29  
**Workstream:** S3-C3 / P2.3 / U0 embeddability  
**Status:** SOURCE-LIMITED APPLICATION AUDIT  
**Canonical status:** No Frozen Core change; no theorem registration  
**Branch:** research/p23-u0-compatibility-status-2026-11-29

---

## 1. Purpose

Apply the established U0-embeddability criteria to the four finite S3-C3 experiments recorded in:

checkpoints/OI-S3-C3-TEMP-CHECKPOINT-002-2026-11-28.md

The audit distinguishes abstract relational span data, abstract apartness amalgamation data, concrete embeddings into the frozen ambient carrier U0, ordinary versus strong amalgamation, and results that can be concluded from the available sources.

No missing embedding is fabricated. No new axiom is introduced.

## 2. Source data recovered

The temporary checkpoint records these relational experiments.

### II-1 — Transitivity

~~~text
A = {a,b}, R_A = {(a,b)}
B = {b,c}, R_B = {(b,c)}
C = {b},   R_C = {}
T_R:
R(x,y) AND R(y,z) -> R(x,z)
~~~

The free relational amalgam omits R(a,c), so it fails transitivity. Adding R(a,c) repairs this particular finite relation.

### II-2 — Transitivity plus quotient invariance

~~~text
I_R:
x~x' AND y~y'
->
(R(x,y) IFF R(x',y'))
~~~

The checkpoint proposes quotient descent followed by transitive closure. The general construction remains conditional on its inducedness and embedding audit.

### II-3 — Transitivity plus negative apartness coupling

~~~text
C_R:
R(x,y) -> NOT(x#y)
~~~

The recorded path R(a,b), R(b,c) forces R(a,c). Under C_R, all these relation endpoints must lie in the same indistinguishability class. The minimal test gives no obstruction.

### II-4 — Transitivity plus positive apartness coupling

~~~text
C_R*:
R(x,y) -> x#y
~~~

The path R(a,b), R(b,c) forces R(a,c), and the coupling then requires a#c. This is consistent with A1-A3 in the minimal test. No general amalgamation theorem or Class III obstruction is established.

## 3. Missing data for the U0 application

The experiments specify relational structures and common-substructure spans. They do not specify, in the recovered checkpoint, all of the following:

1. the actual carrier U0 for each experiment;
2. the complete Boolean apartness relation #0 on U0;
3. the concrete maps uA:A->U0 and uB:B->U0;
4. confirmation that uA and uB are injective and preserve AND reflect apartness;
5. the equality uA o f = uB o g on C;
6. the quotient classes of the images in DS=U0/~0;
7. whether U0 is fixed and non-extendable, or whether an extension U0' is authorized;
8. the complete S3-C3 signature and all coupling constraints that must be preserved by an amalgam.

The source-reconciliation record identifies Volume II III.2-III.5 and Handoff v2.1 §22.1-22.6 as relevant sources. It recovers the general ambient-carrier and embedding rules, but the currently recovered experiment records do not supply the concrete uA/uB maps needed for a span-relative U0 test.

Therefore the exact Proposition B test cannot yet be run on II-1 through II-4 as instances inside the frozen U0.

## 4. What can be tested now

### 4.1 Abstract carrier pushouts

For each relational span, the underlying carrier pushout can be computed.

For II-1:

~~~text
SP = A UNION_C B = {a,b,c}
|SP| = 3
~~~

This is a carrier-level strong pushout of the named sets. It says nothing about whether this three-element object embeds into the actual U0.

The same carrier span is the base of II-2, II-3 and II-4 unless their structures introduce additional identifications. Their relational interpretations differ; their carrier pushout does not automatically change.

### 4.2 What the quotient test would require

Given an actual ambient realization, compute:

~~~text
DS = U0 / ~0
QA = A / ~A
QB = B / ~B
QC = C / ~C
Q = pushout(QA <- QC -> QB)
~~~

Then test:

~~~text
uA(A) INTERSECTION uB(B) = uC(C)
~~~

and verify that the induced map:

~~~text
phi : Q -> DS
~~~

is injective.

Both conditions are necessary and sufficient for the canonical P2.3 carrier pushout to extend the fixed span as an apartness embedding, under the audited construction assumptions.

For absolute embeddability without fixed component maps, the separate fiber-capacity criterion applies. It must not be substituted for the fixed-span test.

## 5. Per-experiment verdict

| Experiment | Abstract relational result | U0-specific P2.3 result | Strong/ordinary classification |
|---|---|---|---|
| II-1 | Free relational amalgam fails transitivity; adding R(a,c) repairs this finite example | NOT TESTABLE from recovered data | NOT CLASSIFIED |
| II-2 | Quotient/transitive-closure alternative is conditional | NOT TESTABLE from recovered data | NOT CLASSIFIED |
| II-3 | Minimal negative-coupling path gives no obstruction | NOT TESTABLE from recovered data | NOT CLASSIFIED |
| II-4 | Minimal positive-coupling path is consistent with A1-A3 | NOT TESTABLE from recovered data | NOT CLASSIFIED |

**Important:** "Not testable" is not "false", "incompatible", or "Class III". It means the concrete ambient realization data required by the criterion have not been recovered.

## 6. Logical safeguards

1. Failure of the free relational amalgam in II-1 is not failure of all relational amalgams.
2. The finite repair in II-1 is not a universal Class II proof.
3. The candidate construction in II-2 is not a registered theorem.
4. The absence of a minimal obstruction in II-3 or II-4 is not a universal compatibility proof.
5. The abstract apartness P2.3 result does not by itself establish compatibility with the complete S3-C3 relational signature.
6. Failure of a particular canonical P2.3 realization would not prove that no alternative strong amalgam exists.
7. Strong amalgamation and ordinary amalgamation must be classified independently.
8. No Class III conclusion is permitted without a proof that every candidate amalgam fails for a specified admissible span.

## 7. Exact next data request

To complete the U0 application, recover from the primary frozen source or its authoritative construction record:

~~~text
U0 = ...
#0 = ...
A, B, C = ...
f:C->A
g:C->B
uA:A->U0
uB:B->U0
uA o f = uB o g
~~~

Also recover the complete S3-C3 relational signature and coupling constraints, plus the formal rule governing whether U0 may be extended to U0'.

If the original design does not specify these objects, record that as a source-level under-specification. Do not repair it by adding an implicit realization rule.

## 8. Current verdict

~~~text
ABSTRACT RELATIONAL SPANS II-1 TO II-4: RECOVERED
ABSTRACT CARRIER PUSHOUT FOR II-1: COMPUTABLE
CONCRETE uA/uB INTO FROZEN U0: NOT RECOVERED
P2.3 FIXED-SPAN TESTS II-1 TO II-4: NOT TESTABLE YET
II-1 FREE RELATIONAL FAILURE: ESTABLISHED FOR THE FINITE EXAMPLE
II-2 ALTERNATIVE CONSTRUCTION: CONDITIONAL
II-3 MINIMAL OBSTRUCTION: NONE FOUND IN RECORDED TEST
II-4 MINIMAL CONTRADICTION: NONE FOUND IN RECORDED TEST
S3-C3 CLASS I/II/III: NOT CLASSIFIED
FROZEN CORE: UNCHANGED
NEW AXIOMS: NONE
THEOREM REGISTRY: UNCHANGED
~~~

## 9. Governance

This record is an application audit and source-gap report only. It does not modify the Frozen Core, Volume II, Volume III, Volume V, theorem registry, or any normative status.

**END OF AUDIT**
