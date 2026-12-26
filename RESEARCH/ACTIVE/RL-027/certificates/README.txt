OMEGA-ISOP / RL-027
CERTIFICATES DIRECTORY GUIDE
DATE: 2026-12-26
STATUS: ORGANIZATIONAL INDEX; NO MATHEMATICAL STATUS CHANGE

PURPOSE
This directory contains machine-readable certificate data, verifier
sources, runners and reproducibility artifacts already used by RL-027.

The subdirectory RESULTS/ is the human-readable catalogue of selected
mathematical results whose exact scope and evidence pointers have been
checked against the live repository.

LAYOUT
- Files in this directory root:
  verifier implementations, exact certificate payloads, runners,
  certificate data and supporting reproducibility artifacts.
- RESULTS/:
  one compact result record per selected certified result, plus an
  index. Each record states the exact claim, domain, assumptions,
  status, limitations and canonical source artifacts.

AUTHORITY
A RESULTS record is a navigation and certification summary. It is NOT
a replacement for the primary proof, checkpoint, audit, verifier or
execution report. The canonical source files remain authoritative.

STATUS DISCIPLINE
- PROVED: only within the exact stated domain and assumptions.
- PROVED UNDER STATED CONDITIONS: supplemental result with all listed
  conditions and dependencies retained.
- INDEPENDENTLY VERIFIED: only for the precise verifier/check performed
  by a genuinely separate verification procedure.
- NUMERICALLY CHECKED: computational check only; never equivalent to
  analytic proof.
- INCOMPLETE / CANDIDATE / NOT VERIFIED: not placed in the certified
  results catalogue as proved claims.

A file's presence in this directory does not itself confer any
scientific status. A Git commit, blob SHA or catalogue entry is not
mathematical proof.

SCOPE SAFEGUARDS
- Keep delta_spec and delta_spec^(pad) distinct.
- Do not infer universal post-grouping estimates from I.63 or I.65.
- Do not transfer branch-specific L_02 or L_11 results to the full
  d=4 K_far or to the original unconstrained epsilon_far.
- Do not transfer fixed-instance or d=3 slab results to other
  dimensions or parameter values.
- I.68 remains open globally. The records here do not close I.68 or
  S8.12 as a whole.
- Frozen Core and Frozen Architecture remain unchanged.

MAINTENANCE
Append a new RESULTS record only after its source proof/audit and exact
scope have been checked. Never overwrite an earlier result record to
silently change its claim or status. Corrections receive a new dated
record and an explicit supersession note.

END
