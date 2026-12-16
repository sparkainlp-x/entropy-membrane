# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Entropy in phase-oscillator membranes (classical toy).

Shannon entropy of phase distribution, common-mode vs independent
noise, Maxwell-demon Landauer accounting, holographic capacity
scaling, healing-triad entropy export. Metaphor only.
"""
import numpy as np

TWO_PI = 2 * np.pi


def wrap(x):
    return (x + np.pi) % TWO_PI - np.pi


def phase_entropy(theta, bins=36):
    """Shannon entropy (nats) per seed row, Miller-Madow corrected."""
    theta = np.atleast_2d(theta)
    idx = ((wrap(theta) + np.pi) / TWO_PI * bins).astype(int) % bins
    out = []
    for row in idx:
        counts = np.bincount(row, minlength=bins).astype(float)
        p = counts[counts > 0] / len(row)
        h = -np.sum(p * np.log(p))
        h += (len(p) - 1) / (2 * len(row))  # Miller-Madow
        out.append(h)
    return np.array(out)


def order_parameter(theta):
    z = np.mean(np.exp(1j * theta), axis=1)
    return np.abs(z), np.angle(z)


def simulate(seeds, K=0.0, a=0.0, sigma=0.7, rho=0.0, N=128,
             steps=1000, dt=0.1, init="uniform", track=False):
    """Vectorized over seeds. Returns dict of final H, R, err (+traj)."""
    rngs = [np.random.default_rng(s) for s in seeds]
    S = len(seeds)
    if init == "uniform":
        theta = np.array([r.uniform(-np.pi, np.pi, N) for r in rngs])
    elif init == "clustered":
        theta = np.array([r.normal(0, 0.05, N) for r in rngs])
    elif init == "narrow":
        theta = np.array([r.normal(0, 0.1, N) for r in rngs])
    else:
        raise ValueError(init)
    H_init = phase_entropy(theta)
    traj_H, traj_R = [], []
    for t in range(steps):
        R, psi = order_parameter(theta)
        eps_i = np.array([r.standard_normal(N) for r in rngs])
        eps_c = np.array([r.standard_normal() for r in rngs])[:, None]
        noise = sigma * np.sqrt(dt) * (
            np.sqrt(1 - rho) * eps_i + np.sqrt(rho) * eps_c)
        theta = theta + dt * (K * R[:, None] * np.sin(psi[:, None] - theta)
                              + a * np.sin(-theta)) + noise
        if track and t % 50 == 0:
            traj_H.append(phase_entropy(theta).mean())
            traj_R.append(order_parameter(theta)[0].mean())
    R, psi = order_parameter(theta)
    return {"H": phase_entropy(theta), "H_init": H_init, "R": R,
            "err": np.abs(wrap(psi)), "theta": theta,
            "traj_H": traj_H, "traj_R": traj_R}


def spearman(x, y):
    def rank(v):
        order = np.argsort(np.argsort(v))
        return order.astype(float)
    rx, ry = rank(np.asarray(x)), rank(np.asarray(y))
    return float(np.corrcoef(rx, ry)[0, 1])


def demon(seeds, bits=3, N=128):
    """Demon measures phase bin (bits/osc) and resets to bin 0."""
    bins = 2 ** bits
    drops = []
    for s in seeds:
        rng = np.random.default_rng(s)
        theta = rng.uniform(-np.pi, np.pi, N)
        h_before = phase_entropy(theta[None, :], bins=bins)[0]
        theta_after = np.zeros(N)  # all reset to target
        h_after = phase_entropy(theta_after[None, :], bins=bins)[0]
        drops.append(h_before - h_after)
    return np.array(drops)


def capacity(nodes, seed=7, noise=0.01, tol=0.05):
    """Max modes M reconstructable (RMSE<tol) from `nodes` measurements."""
    rng = np.random.default_rng(seed)

    def ok(M):
        A = rng.standard_normal((nodes, M)) / np.sqrt(nodes)
        x = rng.standard_normal(M)
        y = A @ x + noise * rng.standard_normal(nodes)
        xh, *_ = np.linalg.lstsq(A, y, rcond=None)
        return np.sqrt(np.mean((xh - x) ** 2)) < tol

    lo, hi = 1, int(nodes * 2) + 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


def triad(seeds, role, N=64, steps=60):
    """Observer/calibrator/healer/triad on 3-channel estimates."""
    errs, Hs = [], []
    for s in seeds:
        rng = np.random.default_rng(s)
        bias = np.array([0.0, 1.0, 0.0])
        w = np.tile(np.array([1 / 3, 1 / 3, 1 / 3]), (N, 1))
        est = np.zeros(N)
        for _ in range(steps):
            ch = bias[None, :] + 0.1 * rng.standard_normal((N, 3))
            ch_est = np.sum(w * ch, axis=1)
            est = est + 0.05 * (ch_est - est)  # stateful estimate
            if role in ("calibrator", "triad"):
                # disagreement reweighting: downweight outlier channel
                med = np.median(ch, axis=1, keepdims=True)
                dev = np.abs(ch - med)
                w = w * np.exp(-0.02 * dev)
                w = w / w.sum(axis=1, keepdims=True)
            if role in ("healer", "triad"):
                est = est + 0.03 * (0.0 - est)  # anchor pull (prereg)
            # observer / baseline: measure only, no actuation
        errs.append(np.mean(np.abs(est)))
        # entropy of estimate distribution (0.02-wide bins on [-0.5,1.0])
        idx = np.clip(((est + 0.5) / 0.02).astype(int), 0, 74)
        counts = np.bincount(idx, minlength=75).astype(float)
        p = counts[counts > 0] / N
        h = -np.sum(p * np.log(p)) + (len(p) - 1) / (2 * N)
        Hs.append(h)
    return np.array(errs), np.array(Hs)
