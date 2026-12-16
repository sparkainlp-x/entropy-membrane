# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run prereg v0.2.0 D1-D4: von Mises entropy floor law."""
import json
import numpy as np
from entropy import simulate, spearman, demon


def besseli(nu, x, terms=200):
    """Modified Bessel I_nu(x) by series (nu=0,1)."""
    import math
    x = float(x)
    total = 0.0
    term = (x / 2) ** nu / math.factorial(nu)
    for k in range(terms):
        if k > 0:
            term *= (x / 2) ** 2 / (k * (k + nu))
        total += term
        if term < 1e-16 * total:
            break
    return total


def kappa_from_R(R):
    if R <= 1e-9:
        return 0.0
    lo, hi = 0.0, 200.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if besseli(1, mid) / besseli(0, mid) < R:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def H_pred(R, bins=36):
    k = kappa_from_R(min(R, 0.999999))
    return float(np.log(2 * np.pi * besseli(0, k)) - k * R
                 - np.log(2 * np.pi / bins))


def evaluate(seeds):
    r = {}
    cells = []
    for K in [0, 0.5, 1, 2, 4]:
        for sigma in [0.35, 0.7, 1.4]:
            o = simulate(seeds, K=K, sigma=sigma, init="uniform")
            H, R = float(o["H"].mean()), float(o["R"].mean())
            cells.append({"K": K, "sigma": sigma, "H": H, "R": R,
                          "H_pred": H_pred(R)})
    rmse = float(np.sqrt(np.mean([(c["H"] - c["H_pred"]) ** 2
                                   for c in cells])))
    sp = spearman([c["H"] for c in cells], [c["R"] for c in cells])
    r["D1"] = {"cells": cells, "rmse": rmse, "spearman": sp,
               "pass": bool(rmse < 0.12 and sp <= -0.95)}
    floor = [c for c in cells if c["K"] == 4]
    floor.sort(key=lambda c: c["sigma"])
    r["D2"] = {"floor": floor,
               "pass": bool(floor[0]["H"] < floor[1]["H"] < floor[2]["H"]
                            and all(abs(c["H"] - c["H_pred"]) < 0.15
                                    for c in floor)
                            and floor[1]["H"] > 1.5)}
    varR = {}
    for K in [0, 0.2, 0.5, 1, 2, 4]:
        o = simulate(seeds, K=K, sigma=0.7, init="uniform")
        varR[str(K)] = float(o["R"].var())
    r["D3"] = {"var_R": varR,
               "pass": bool(varR["0.5"] > 5 * varR["0"]
                            and varR["0.5"] > 5 * varR["4"])}
    drops = demon(seeds, bits=1)
    r["D4"] = {"drop_nats": float(drops.mean()),
               "pass": bool(drops.mean() <= np.log(2) + 0.01
                            and drops.mean() >= 0.5 * np.log(2))}
    return r


if __name__ == "__main__":
    primary = evaluate(list(range(201, 265)))
    robust = evaluate(list(range(301, 365)))
    verdicts = {c: primary[c]["pass"] for c in primary}
    agree = all(primary[c]["pass"] == robust[c]["pass"] for c in primary)
    out = {"primary": primary, "robustness": robust,
           "verdicts": verdicts, "robustness_agree": agree,
           "pass_count": f"{sum(verdicts.values())}/4"}
    with open("results_v0.2.0.json", "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({"verdicts": verdicts, "agree": agree}, indent=2))
    print("D1 rmse", primary["D1"]["rmse"], "spearman", primary["D1"]["spearman"])
    for c in primary["D1"]["cells"]:
        print(c)
    print("D3", primary["D3"]); print("D4", primary["D4"])
