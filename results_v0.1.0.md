<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.1.0 — 5/6 PASS (C1 FAIL kept)

Primary seeds 1-32, robustness 101-132 agree on every verdict.
Prereg frozen before measuring (`prereg_v0.1.0.md`).

| Claim | Verdict | Numbers |
|---|---|---|
| C1 entropy-lock | **FAIL** | Spearman(H,R)=-1.000 but H(K=4)=1.909 > 0.5*H(K=0)=1.785. H: 3.570,3.566,3.461,2.663,2.240,1.909 for K=0..4; R: 0.075..0.960. Entropy has a noise floor. |
| C2 common-mode | PASS | rho=1: H=0.000, R=1.000, err=1.532. rho=0: H=2.232, R=0.924, err=0.458. Perfectly ordered, perfectly wrong. |
| C3 demon Landauer | PASS | Drop 2.079 nats/osc vs memory 3*ln2=2.079. Accounting identity, near-tautological from uniform init — disclosed. |
| C4 second law | PASS | Undriven H 0.981 -> 3.564 (max ln36=3.584). Driven K=a=3: H=1.453, negentropy 2.131 nats imported. |
| C5 holographic scaling | PASS | Boundary capacity 28/55/119 (B=28/60/124), slope 1.044 (area). Volume 58/247/983, slope 2.042. Rank-bound architecture check. |
| C6 triad export | PASS | Err baseline/observer 0.318, calibrator 0.183, healer 0.204, triad 0.109 (<0.7*0.183). H triad 0.634 <= healer 0.658. Observer identical to baseline (architectural). |

Exploratory: rho sweep H 2.232->1.867->1.105->0.844->0.000 while err
0.458->1.307->1.432->1.480->1.532 (entropy falls, error rises with
correlation). Anchor sweep a=0..4: H 3.570->1.906, err 1.757->0.020.
var(R) peaks at K=0.5 (0.0204 vs 0.0011 at K=0). 1-bit demon drop
0.693 nats = ln2 bound.

Honest caveats: C3/C5/observer-zero are accounting/architecture
checks, not discoveries. C2 err ratio 3.34 primary / 3.51 robustness,
bar was 3 — passes, not by a wide margin. Classical toy only.
