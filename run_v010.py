# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run prereg v0.1.0 claims C1-C6 + exploratory. Writes results JSON/MD."""
import json
import numpy as np
from entropy import simulate, spearman, demon, capacity, triad

PRIMARY = list(range(1, 33))
ROBUST = list(range(101, 133))


def evaluate(seeds):
    r = {}
    # C1
    Ks = [0, 0.2, 0.5, 1, 2, 4]
    Hs, Rs = [], []
    for K in Ks:
        o = simulate(seeds, K=K, sigma=0.7, rho=0.0, init="uniform")
        Hs.append(float(o["H"].mean())); Rs.append(float(o["R"].mean()))
    r["C1"] = {"K": Ks, "H": Hs, "R": Rs, "spearman": spearman(Hs, Rs),
               "pass": bool(spearman(Hs, Rs) <= -0.9 and Hs[-1] <= 0.5 * Hs[0])}
    # C2
    o1 = simulate(seeds, K=2, sigma=0.7, rho=1.0, init="clustered")
    o0 = simulate(seeds, K=2, sigma=0.7, rho=0.0, init="clustered")
    r["C2"] = {"H_common": float(o1["H"].mean()), "H_indep": float(o0["H"].mean()),
               "err_common": float(o1["err"].mean()), "err_indep": float(o0["err"].mean()),
               "R_common": float(o1["R"].mean()), "R_indep": float(o0["R"].mean()),
               "pass": bool(o1["H"].mean() < o0["H"].mean() - 0.2
                            and o1["err"].mean() > 3 * o0["err"].mean()
                            and o1["err"].mean() > 0.5)}
    # C3
    drops = demon(seeds, bits=3)
    mem = 3 * np.log(2)
    r["C3"] = {"drop_nats_per_osc": float(drops.mean()), "memory_nats": float(mem),
               "pass": bool(drops.mean() <= mem + 0.01 and drops.mean() >= 0.8 * mem)}
    # C4
    und = simulate(seeds, K=0, a=0, sigma=0.5, init="narrow")
    drv = simulate(seeds, K=3, a=3, sigma=0.5, init="narrow")
    r["C4"] = {"H_init": float(und["H_init"].mean()),
               "H_undriven": float(und["H"].mean()),
               "H_driven": float(drv["H"].mean()),
               "negentropy_driven": float(np.log(36) - drv["H"].mean()),
               "pass": bool(und["H"].mean() > und["H_init"].mean() + 1.0
                            and und["H"].mean() > 3.0
                            and drv["H"].mean() < 1.5
                            and np.log(36) - drv["H"].mean() > 2.0)}
    # C5
    Ls = [8, 16, 32]
    cap_b = [capacity(4 * L - 4, seed=7 + L) for L in Ls]
    cap_v = [capacity(L * L, seed=11 + L) for L in Ls]
    slope_b = float(np.polyfit(np.log(Ls), np.log(cap_b), 1)[0])
    slope_v = float(np.polyfit(np.log(Ls), np.log(cap_v), 1)[0])
    r["C5"] = {"L": Ls, "boundary_nodes": [4 * L - 4 for L in Ls],
               "cap_boundary": cap_b, "cap_volume": cap_v,
               "slope_boundary": slope_b, "slope_volume": slope_v,
               "pass": bool(0.75 <= slope_b <= 1.25 and 1.75 <= slope_v <= 2.25
                            and all(c <= 1.05 * (4 * L - 4)
                                    for c, L in zip(cap_b, Ls)))}
    # C6
    roles = {}
    for role in ["baseline", "observer", "calibrator", "healer", "triad"]:
        e, h = triad(seeds, role)
        roles[role] = {"err": float(e.mean()), "H": float(h.mean())}
    r["C6"] = {"roles": roles,
               "pass": bool(abs(roles["observer"]["H"] - roles["baseline"]["H"]) < 0.05
                            and roles["triad"]["err"] < 0.7 * min(
                                roles["calibrator"]["err"], roles["healer"]["err"])
                            and roles["triad"]["H"] <= min(
                                roles["calibrator"]["H"], roles["healer"]["H"]) + 0.05)}
    return r


def exploratory(seeds):
    ex = {}
    rhos = [0, 0.5, 0.9, 0.95, 1.0]
    ex["rho_sweep"] = []
    for rho in rhos:
        o = simulate(seeds, K=2, sigma=0.7, rho=rho, init="clustered")
        ex["rho_sweep"].append({"rho": rho, "H": float(o["H"].mean()),
                                "err": float(o["err"].mean()),
                                "R": float(o["R"].mean())})
    ex["anchor_sweep"] = []
    for a in [0, 0.5, 1, 2, 4]:
        o = simulate(seeds, K=0, a=a, sigma=0.7, init="uniform")
        ex["anchor_sweep"].append({"a": a, "H": float(o["H"].mean()),
                                   "err": float(o["err"].mean()),
                                   "R": float(o["R"].mean())})
    ex["fluctuation"] = []
    for K in [0, 0.2, 0.5, 1, 2, 4]:
        o = simulate(seeds, K=K, sigma=0.7, init="uniform")
        ex["fluctuation"].append({"K": K, "var_R": float(o["R"].var()),
                                  "H": float(o["H"].mean())})
    d1 = demon(seeds, bits=1)
    ex["demon_1bit"] = {"drop_nats": float(d1.mean()),
                        "memory_nats": float(np.log(2))}
    return ex


if __name__ == "__main__":
    primary = evaluate(PRIMARY)
    robust = evaluate(ROBUST)
    ex = exploratory(PRIMARY)
    verdicts = {c: primary[c]["pass"] for c in primary}
    agree = all(primary[c]["pass"] == robust[c]["pass"] for c in primary)
    out = {"primary": primary, "robustness": robust,
           "exploratory": ex, "verdicts": verdicts,
           "robustness_agree": agree,
           "pass_count": f"{sum(verdicts.values())}/6"}
    with open("results_v0.1.0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({"verdicts": verdicts, "agree": agree}, indent=2))
    for c in primary:
        print(c, json.dumps(primary[c])[:400])
    print("EXPLORATORY", json.dumps(ex)[:1200])
