# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import numpy as np
from entropy import phase_entropy, order_parameter, demon, capacity, triad, simulate
from run_v020 import H_pred, kappa_from_R, besseli


def test_entropy_uniform_near_max():
    rng = np.random.default_rng(0)
    theta = rng.uniform(-np.pi, np.pi, (8, 4096))
    H = phase_entropy(theta).mean()
    assert abs(H - np.log(36)) < 0.05


def test_entropy_clustered_low():
    theta = np.zeros((4, 128))
    assert phase_entropy(theta).mean() < 0.01


def test_order_parameter():
    R, psi = order_parameter(np.zeros((2, 64)))
    assert np.allclose(R, 1.0) and np.allclose(psi, 0.0)


def test_demon_landauer_bound():
    drops = demon(list(range(1, 9)), bits=3)
    assert drops.mean() <= 3 * np.log(2) + 0.01
    assert drops.mean() >= 0.8 * 3 * np.log(2)


def test_capacity_rank_bound():
    assert capacity(28, seed=15) <= 28 * 1.05


def test_triad_observer_no_actuation():
    e_o, h_o = triad([1, 2, 3], "observer")
    e_b, h_b = triad([1, 2, 3], "baseline")
    assert np.allclose(e_o, e_b) and np.allclose(h_o, h_b)


def test_common_mode_ordered_but_wrong():
    o = simulate(list(range(1, 9)), K=2, sigma=0.7, rho=1.0,
                 init="clustered")
    assert o["R"].mean() > 0.99
    assert o["err"].mean() > 0.5


def test_von_mises_entropy_limits():
    assert abs(H_pred(0.0) - np.log(36)) < 0.01
    assert H_pred(0.96) < H_pred(0.5) < H_pred(0.1)
    assert kappa_from_R(0.0) == 0.0
    assert besseli(0, 0.0) == 1.0
