"""Tests for LP implementation (lp_solver.py)."""

import numpy as np
import pytest
from lp_solver import solve_lp


class TestSolveLp:
    def test_known_optimum(self):
        # max 2*x1 + 3*x2, s.t. x1 + 2*x2 <= 8, 4*x1 <= 16, 4*x2 <= 12
        result = solve_lp(
            [-2, -3],
            A_ub=[[1, 2], [4, 0], [0, 4]],
            b_ub=[8, 16, 12],
            bounds=[(0, None), (0, None)],
        )

        assert result["success"]
        assert np.allclose(result["x"], [4, 2], atol=1e-8)
        assert np.isclose(result["fun"], -14.0)


@pytest.mark.optional
class TestSolveIlp:
    def test_knapsack_optimum(self):
        pytest.importorskip("pulp")
        from lp_solver import solve_ilp

        values = [8, 10, 6, 3]
        weights = [5, 6, 4, 1]
        result = solve_ilp(
            [-v for v in values],
            A_ub=np.array([weights]),
            b_ub=[15],
            bounds=[(0, 1)] * 4,
            maximize=False,
        )

        assert result["status"] == "Optimal"
        assert np.allclose(result["x"], [1, 1, 1, 0])
        assert np.isclose(-result["obj_val"], 24.0)
        assert np.dot(result["x"], weights) <= 15
