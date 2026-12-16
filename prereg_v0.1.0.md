<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.1.0 — entropy-membrane (FROZEN before measuring)

Classical toy simulation only. Phase-oscillator membrane, N=128 unless
stated, dt=0.1, 1000 steps unless stated, primary seeds 1-32,
robustness seeds 101-132 (verdicts must agree; bars unchanged).

Entropy: Shannon entropy (nats) of the phase histogram, 36 bins on
[-pi, pi), Miller-Madow finite-sample correction. Lock: Kuramoto order
parameter R. Error: |wrap(mean phase)| vs target 0 unless stated.
Negentropy J = ln(36) - H.

Dynamics: dtheta = K*R*sin(psi-theta)*dt + a*sin(-theta)*dt
+ sigma*sqrt(dt)*(sqrt(1-rho)*eps_i + sqrt(rho)*eps_common).

## Claims (bars frozen)

- **C1 Entropy-lock anticorrelation.** K in {0,0.2,0.5,1,2,4}, a=0,
  sigma=0.7, rho=0, init uniform. PASS iff Spearman(H,R) over the six
  K means <= -0.9 AND H(K=4) <= 0.5*H(K=0).
- **C2 Common-mode: low entropy, high error.** K=2, a=0, sigma=0.7,
  init theta ~ N(0,0.05). Compare rho=1 vs rho=0. PASS iff
  H(rho=1) < H(rho=0) - 0.2 nats AND err(rho=1) > 3*err(rho=0)
  AND err(rho=1) > 0.5 rad. (Ordered is not healed.)
- **C3 Maxwell-demon Landauer accounting.** 8-bin phase entropy.
  Demon measures each oscillator's bin (3 bits/oscillator memory) and
  resets it to bin 0, init uniform. PASS iff system entropy drop per
  oscillator (nats) <= demon memory per oscillator (3*ln2) + 0.01
  AND drop >= 0.8 * 3*ln2 (demon actually sorts). Accounting check:
  total entropy (system + demon memory) does not decrease.
- **C4 Second law: undriven vs driven.** Init theta ~ N(0,0.1),
  sigma=0.5. Undriven K=a=0; driven K=a=3. PASS iff undriven
  H_final > H_init + 1.0 AND H_final > 3.0 (rises toward ln36=3.58)
  AND driven H_final < 1.5 AND driven negentropy J > 2.0 nats
  (order in the driven system is imported, not free).
- **C5 Holographic capacity scaling (toy).** LxL lattice, L in
  {8,16,32}. Encoding matrix Gaussian, measurement noise 0.01,
  capacity = max pattern modes M with least-squares reconstruction
  RMSE < 0.05 (binary search). Boundary encoding uses B=4L-4 nodes;
  volume encoding uses V=L^2 nodes. PASS iff log-log slope of
  boundary capacity vs L in [0.75,1.25] (area law) AND volume slope
  in [1.75,2.25] AND boundary capacity <= 1.05*B at every L
  (rank bound). Architectural linear-algebra check, not physics.
- **C6 Triad entropy export.** N=64 agents, 3 channels (one biased
  +1.0, two unbiased, channel noise 0.1), weights init 1/3, 60 steps.
  Observer = measure disagreement only. Calibrator = disagreement
  reweighting. Healer = anchor pull 0.03/step toward 0. Triad = all.
  PASS iff |H_observer - H_baseline| < 0.05 (observer alone exports
  nothing) AND triad error < 0.7 * min(calibrator, healer errors)
  AND H_triad <= min(H_calibrator, H_healer) + 0.05.

## Exploratory (no bars, reported as measured)

Rho sweep {0,0.5,0.9,0.95,1} entropy/error; anchor sweep; fluctuation
var(R) and |dH| across K (transition entropy production proxy);
demon with 1-bit sign measurement.

## Non-claims

Classical toy. No claim about thermodynamics of the universe, real
black-hole entropy, consciousness, or simulation. Landauer bound used
as accounting identity in nats (kT=1), not measured heat.
