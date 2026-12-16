<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.2.0 — entropy floor law (primary 4/4, robustness D1 sub-bar FAIL)

Fresh seeds primary 201-264, robustness 301-364. Prereg frozen
(`prereg_v0.2.0.md`). v0.1.0 C1 stays FAIL.

| Claim | Verdict | Numbers |
|---|---|---|
| D1 universal H(R) collapse | PASS primary / **robustness Spearman FAIL** | Primary RMSE(H-H_pred)=0.024 nats over 15 K x sigma cells, Spearman -0.989. Robustness RMSE=0.025 (pass) but Spearman -0.929 misses frozen -0.95 bar (near-uniform cells tie in H). Not a clean sweep. |
| D2 entropy floor vs noise | PASS both | K=4: H=1.227 (sigma=0.35), 1.894 (0.7), 2.713 (1.4); von Mises predictions 1.170/1.886/2.742, all within 0.06. Floor >1.5 at sigma=0.7 corrects C1. |
| D3 transition fluctuation peak | PASS both | var(R): K=0: 0.00211, 0.5: 0.01338, 4: 0.0000258. Peak >6x low-K, >500x high-K. |
| D4 partial demon | PASS both | 1-bit drop 0.694 nats vs ln2=0.693 bound. |

Law: stationary entropy is a function of lock alone,
H(R) = ln(2*pi*I0(kappa)) - kappa*R - ln(binwidth), kappa from
R=I1(kappa)/I0(kappa), accurate to ~0.024 nats across coupling and
noise. Coupling cannot push entropy below the noise-set floor;
only reducing sigma or adding anchor (export) lowers it further.

Classical toy only. No thermodynamics-of-universe claim.
