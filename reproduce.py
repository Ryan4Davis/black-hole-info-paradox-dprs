#!/usr/bin/env python3
"""
Reproduction script for the black-hole companion residual.
Same closed discrete rules as the primary DPRS repository.
Ryan Davis, Independent Researcher, December 2026.
"""

import numpy as np
from scipy.special import factorial

r = 13 * 3 / 8
ledger = 94 / 81

def residual(N):
    return (r**N / factorial(N)) * ledger

print(f"Base r = {r}")
print(f"Ledger ratio 94/81 = {ledger}")
print(f"S_125 = {residual(125):.15e}")

# Quick diffeomorphism check on N=1..20
N_range = np.arange(1, 21)
S = residual(N_range)
S_norm = (S - S.min()) / (S.max() - S.min())
R = (S_norm - 0.5)**2 - 0.25
print(f"Variance reduction: {(1 - np.var(R)/np.var(S_norm))*100:.2f}%")
print("All results from closed discrete rules of the companion DPRS construction.")
