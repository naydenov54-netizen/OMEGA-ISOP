#!/usr/bin/env python3
"""Exact-rational downstream checker for the d=4, kappa=1
S812-10 composite admissibility threshold.

This script checks arithmetic consequences of pinned rational
interval endpoints. It does NOT regenerate or independently verify
the source root brackets, F3 grid, or epsilon_far B&B certificate.
Those source proofs are pinned in the accompanying audit record.
Only Python's standard-library fractions.Fraction is used.
"""
from fractions import Fraction as F

# I.41: independently verified root brackets for d=4, kappa=1.
X0_LO = F(
    146148302004723560936504128278690581,
    166153499473114484112975882535043072,
)
XMIN_HI = F(
    232153168516434094563740060716863481,
    332306998946228968225951765070086144,
)

# Primary N2-B.3 certified conservative preprocessing tuple.
C0_LO = F(50414867169861759, 125000000000000000)
LMAX_HI = F(617448409755531077, 200000000000000000)
X0_HI = F(879598097350793751, 10**18)

# F3 residual grid v0.4, exact row q=1/2:
# u_3(1/2) is enclosed above by U3_HI.
U3_HI = F(86650753, 100663296)

def P4(x: F) -> F:
    return x * x + (1 - x) * (1 - x) / F(3)

def P3(u: F) -> F:
    return u * u + (1 - u) * (1 - u) / F(2)

N = 3
COMMON_THRESHOLD = F(1, 10000)

# epsilon_rank = c0*(1-x0)/(16*n^2*Lmax).
EPS_RANK_LO = C0_LO * (1 - X0_HI) / (16 * N * N * LMAX_HI)

# epsilon_I = F4(s0)-F4(s1), with F4(s0)=P4(x0),
# F4(s1)=P4(xmin), and P4 increasing on x>1/4.
EPS_I_LO = P4(X0_LO) - P4(XMIN_HI)

# For d=4,kappa=1, s0=1/2 <= ln(3), so
# epsilon_b = [F4(1/2)-F3(1/2)]/2.
# P3 is increasing on u>1/3 and U3_HI is the certified
# upper endpoint of the q=1/2 residual-grid root bracket.
EPS_B_LO = (P4(X0_LO) - P3(U3_HI)) / 2

# I.47 lower bound, source-reconciled to the exact S812-10
# epsilon_far(4,1) by I.67.
EPS_FAR_LO = F(913, 500000)

def main() -> None:
    assert F(1, 4) < XMIN_HI < X0_LO < X0_HI < 1
    assert F(1, 3) < U3_HI < 1
    assert P4(X0_LO) > P4(XMIN_HI)

    assert EPS_RANK_LO > COMMON_THRESHOLD
    assert EPS_I_LO > COMMON_THRESHOLD
    assert EPS_B_LO > COMMON_THRESHOLD
    assert EPS_FAR_LO > COMMON_THRESHOLD

    # epsilon < epsilon0=min(epsilon_I,epsilon_far,epsilon_rank)
    # and epsilon <= epsilon_b. All four components exceed
    # COMMON_THRESHOLD, hence [0,1/10000) is admissible.
    assert min(EPS_RANK_LO, EPS_I_LO, EPS_FAR_LO) > COMMON_THRESHOLD
    assert EPS_B_LO > COMMON_THRESHOLD

    print("PASS: exact-rational downstream comparisons.")
    print("epsilon_rank lower =", EPS_RANK_LO)
    print("epsilon_I lower    =", EPS_I_LO)
    print("epsilon_b lower    =", EPS_B_LO)
    print("epsilon_far lower  =", EPS_FAR_LO)
    print("Certified common threshold: 0 <= epsilon < 1/10000.")

if __name__ == "__main__":
    main()
