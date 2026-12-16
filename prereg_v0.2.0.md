<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.2.0 — entropy floor law (FROZEN before measuring)

v0.1.0 C1 FAILED: Spearman(H,R) = -1.0 but H(K=4)=1.909 > 0.5*H(K=0)
=1.785. C1 stays FAIL. Corrected hypothesis: stationary phase
distribution is approximately von Mises with concentration kappa
inferred from R = I1(kappa)/I0(kappa); histogram entropy is then
H_pred = ln(2*pi*I0(kappa)) - kappa*R - ln(binwidth), binwidth=2pi/36.
Entropy has a noise-set floor; lock does not send H to zero.

Fresh seeds: primary 201-264, robustness 301-364. Same dynamics and
entropy definition as v0.1.0. Bars frozen:

- **D1 Universal H(R) collapse.** Grid K in {0,0.5,1,2,4} x sigma in
  {0.35,0.7,1.4}, a=0, rho=0, init uniform (15 cells). PASS iff
  RMSE(H_measured - H_pred(R_measured)) over cells < 0.12 nats AND
  Spearman(H,R) over cells <= -0.95.
- **D2 Entropy floor rises with noise.** K=4, sigma in {0.35,0.7,1.4}.
  PASS iff H strictly increasing in sigma AND each H within 0.15 nats
  of H_pred(R) AND H(sigma=0.7) > 1.5 (floor, correcting C1).
- **D3 Transition fluctuation peak.** sigma=0.7, K in {0,0.2,0.5,1,2,4}.
  PASS iff var(R) at K=0.5 > 5x var(R) at K=0 AND > 5x var(R) at K=4
  (entropy-production / susceptibility proxy peaks at transition).
- **D4 Partial demon.** 1-bit sign measurement demon, init uniform,
  2-bin entropy. PASS iff drop <= ln2 + 0.01 AND drop >= 0.5*ln2.

Non-claims unchanged: classical toy, accounting identities in nats,
no thermodynamics-of-universe claim.
