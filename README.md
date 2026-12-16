<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# entropy-membrane

Entropy in phase-oscillator membranes: Shannon entropy of the phase
distribution, negentropy/order, common-mode vs independent noise,
Maxwell-demon Landauer accounting, holographic capacity scaling,
healing-triad entropy export, second-law bookkeeping. Classical toy
simulation, preregistered claims, frozen bars, FAILs kept.

**Headline law (v0.2.0): stationary entropy is a function of lock
alone.** H(R) = ln(2*pi*I0(kappa)) - kappa*R - ln(binwidth) with
R = I1(kappa)/I0(kappa) predicts measured histogram entropy to
RMSE 0.024 nats across 15 coupling x noise cells. Entropy has a
noise-set floor (K=4: H=1.23/1.89/2.71 at sigma=0.35/0.7/1.4);
coupling alone cannot reach zero entropy.

**Measured v0.1.0: 5/6 PASS.** Common-mode noise gives H=0.000,
R=1.000, error 1.532 rad — perfectly ordered, perfectly wrong;
independent noise H=2.232, error 0.458. Undriven entropy rises
0.981 -> 3.564 (max 3.584); driven negentropy 2.131 nats is
imported, not free. Boundary encoding capacity scales with slope
1.044 (area), volume 2.042. Triad error 0.109 vs calibrator 0.183 /
healer 0.204 / observer 0.318. **C1 FAIL kept:** H(K=4)=1.909 did
not halve H(K=0)=3.570 despite Spearman(H,R)=-1.0 — the failure
that produced the floor law.

**v0.2.0 honesty:** primary seeds 4/4; robustness D1 Spearman
-0.929 misses the frozen -0.95 bar (RMSE passes). Reported, not
smoothed.

## Non-claims (explicit)

Classical toy simulation only. Metaphor. No claim about real
thermodynamics, black-hole entropy, the holographic principle in
nature, consciousness, or simulation. Landauer bound is used as
accounting in nats (kT=1), not measured heat. Demon/capacity/
observer checks are architecture/accounting identities, disclosed
as such in results.

## Files

- `entropy.py` — model (simulate, phase_entropy, demon, capacity, triad)
- `prereg_v0.1.0.md`, `prereg_v0.2.0.md` — frozen before measuring
- `run_v010.py`, `run_v020.py` — reproduce results JSON
- `results_v0.1.0.md/.json`, `results_v0.2.0.md/.json`
- `test_entropy.py` — 8 tests

Run: `python run_v010.py && python run_v020.py && python -m pytest -q`
(numpy only).

Measured. Not claimed.
