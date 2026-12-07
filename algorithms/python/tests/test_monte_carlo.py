"""Tests for Monte Carlo implementation (monte_carlo.py)."""

import numpy as np
import pytest
from monte_carlo import mc_integrate, mc_queue_sim


class TestMcIntegrate:
    def test_integral_and_standard_error(self):
        n = 200_000
        estimate, std_err = mc_integrate(np.sin, 0, np.pi, n=n)

        assert np.isclose(estimate, 2.0, atol=0.02)
        # sd of the estimator: (b-a) * sqrt(Var(sin U) / n), U ~ Uniform(0, pi)
        expected = np.pi * np.sqrt((0.5 - (2 / np.pi) ** 2) / n)
        assert np.isclose(std_err, expected, rtol=0.05)

    def test_requires_at_least_two_samples(self):
        with pytest.raises(ValueError, match="至少为 2"):
            mc_integrate(np.sin, 0, 1, n=1)


class TestMcQueueSim:
    def test_unstable_queue_rejected(self):
        with pytest.raises(ValueError, match="service_rate > arrival_rate"):
            mc_queue_sim(arrival_rate=8, service_rate=5, num_customers=100)

    def test_non_positive_rate_rejected(self):
        with pytest.raises(ValueError, match="必须为正"):
            mc_queue_sim(arrival_rate=0, service_rate=5, num_customers=100)
